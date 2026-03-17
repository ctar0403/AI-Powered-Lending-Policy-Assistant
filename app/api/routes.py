import os
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.schemas import QuestionRequest, AnswerResponse, UploadResponse
from app.services.document_processor import DocumentProcessor
from app.services.vector_db import VectorDatabase
from app.services.llm_service import LLMService
from app.utils.logger import logger, log_question_answer
from app.config import settings

router = APIRouter()

# Initialize services
doc_processor = DocumentProcessor()
vector_db = VectorDatabase()
llm_service = LLMService()

# Create upload directory
os.makedirs(settings.upload_directory, exist_ok=True)

@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """
    Upload and process policy documents (.txt, .pdf, .docx)
    - Extracts text from document
    - Splits into chunks
    - Stores embeddings in vector database
    """
    # Validate file extension
    allowed_extensions = ['.txt', '.pdf', '.docx']
    file_ext = os.path.splitext(file.filename)[1].lower()
    
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400, 
            detail=f"Unsupported file format. Allowed: {', '.join(allowed_extensions)}"
        )
    
    # Save uploaded file
    file_path = os.path.join(settings.upload_directory, file.filename)
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        logger.info(f"File uploaded: {file.filename}")
        
        # Extract text
        text = doc_processor.extract_text(file_path, file.filename)
        
        # Split into chunks
        chunks = doc_processor.split_text(text)
        
        # Store in vector database
        chunks_created = vector_db.add_documents(chunks, file.filename)
        
        return UploadResponse(
            message="Document uploaded and processed successfully",
            filename=file.filename,
            chunks_created=chunks_created
        )
    
    except Exception as e:
        logger.error(f"Error processing upload: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    """
    Answer questions based on uploaded policy documents
    - Searches vector database for relevant context
    - Uses LLM to generate answer based on context
    - Returns "Information not found in policy." if no relevant info found
    """
    try:
        question = request.question
        logger.info(f"Received question: {question}")
        
        # Search for relevant context
        documents, sources = vector_db.search(question, n_results=3)
        
        # Combine context
        context = "\n\n".join(documents) if documents else ""
        
        # Generate answer using LLM
        answer, token_usage = llm_service.generate_answer(question, context)
        
        # Log the interaction
        log_question_answer(question, context, answer, token_usage)
        
        return AnswerResponse(
            question=question,
            answer=answer,
            sources=list(set(sources)),  # Remove duplicates
            token_usage=token_usage
        )
    
    except Exception as e:
        logger.error(f"Error processing question: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
