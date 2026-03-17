import os
from typing import List, Tuple
import chromadb
from chromadb.config import Settings as ChromaSettings
from langchain_openai import OpenAIEmbeddings
from app.config import settings
from app.utils.logger import logger

class VectorDatabase:
    def __init__(self):
        # Create persist directory if it doesn't exist
        os.makedirs(settings.chroma_persist_directory, exist_ok=True)
        
        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=settings.chroma_persist_directory,
            settings=ChromaSettings(anonymized_telemetry=False)
        )
        
        # Initialize OpenAI embeddings
        self.embeddings = OpenAIEmbeddings(
            openai_api_key=settings.openai_api_key
        )
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name="policy_documents",
            metadata={"hnsw:space": "cosine"}
        )
        
        logger.info("Vector database initialized")
    
    def add_documents(self, texts: List[str], filename: str) -> int:
        """Add document chunks to vector database"""
        try:
            # Generate embeddings
            embeddings = self.embeddings.embed_documents(texts)
            
            # Create IDs and metadata
            ids = [f"{filename}_{i}" for i in range(len(texts))]
            metadatas = [{"source": filename, "chunk_id": i} for i in range(len(texts))]
            
            # Add to collection
            self.collection.add(
                embeddings=embeddings,
                documents=texts,
                metadatas=metadatas,
                ids=ids
            )
            
            logger.info(f"Added {len(texts)} chunks from {filename} to vector database")
            return len(texts)
        
        except Exception as e:
            logger.error(f"Error adding documents to vector database: {str(e)}")
            raise
    
    def search(self, query: str, n_results: int = 3) -> Tuple[List[str], List[str]]:
        """Search for relevant documents based on query"""
        try:
            # Generate query embedding
            query_embedding = self.embeddings.embed_query(query)
            
            # Search in collection
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results
            )
            
            # Extract documents and sources
            documents = results['documents'][0] if results['documents'] else []
            metadatas = results['metadatas'][0] if results['metadatas'] else []
            sources = [m.get('source', 'unknown') for m in metadatas]
            
            logger.info(f"Found {len(documents)} relevant chunks for query")
            return documents, sources
        
        except Exception as e:
            logger.error(f"Error searching vector database: {str(e)}")
            raise
