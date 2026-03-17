# AI-Powered Lending Policy Assistant

A backend API that allows users to upload lending policy documents and ask questions about them using AI. The system uses vector embeddings and OpenAI GPT-4 to provide accurate answers based strictly on the uploaded documents.

## Features

- 📄 **Document Upload**: Support for .txt, .pdf, and .docx files
- 🔍 **Intelligent Search**: Vector-based semantic search using ChromaDB
- 🤖 **AI-Powered Answers**: GPT-4 integration for accurate responses
- 📊 **Comprehensive Logging**: Timestamped logs of all queries and responses
- 🔒 **Strict Context**: Answers only from uploaded documents, no hallucinations
- 🐳 **Docker Support**: Easy containerization and deployment
- 🌐 **Simple Frontend**: HTML interface for testing

## Tech Stack

- **Backend**: FastAPI (Python)
- **LLM**: OpenAI GPT-4
- **Vector Database**: ChromaDB (local, persistent)
- **Document Processing**: pypdf, python-docx
- **Embeddings**: OpenAI text-embedding-ada-002

## Project Structure

```
AI-Powered Lending Policy Assistant/
├── app/
│   ├── api/
│   │   └── routes.py          # API endpoints
│   ├── services/
│   │   ├── document_processor.py  # Document parsing and chunking
│   │   ├── vector_db.py          # Vector database operations
│   │   └── llm_service.py        # LLM integration
│   ├── models/
│   │   └── schemas.py            # Pydantic models
│   ├── utils/
│   │   └── logger.py             # Logging utilities
│   ├── config.py                 # Configuration management
│   └── main.py                   # FastAPI application
├── logs/                         # Application logs
├── uploads/                      # Uploaded documents
├── data/                         # ChromaDB storage
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker configuration
├── test_api.py                   # API test script
├── frontend.html                 # Simple web interface
├── sample_policy.txt             # Sample policy document
└── README.md                     # This file
```

## Installation

### Prerequisites

- Python 3.11 or higher
- OpenAI API key

### Step 1: Clone or Download the Project

```bash
cd "AI-Powered Lending Policy Assistant"
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```env
OPENAI_API_KEY=sk-your-actual-openai-api-key-here
CHROMA_PERSIST_DIRECTORY=./data/chroma
LOG_DIRECTORY=./logs
UPLOAD_DIRECTORY=./uploads
```

## Running the Application

### Option 1: Run Locally

```bash
# From project root
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

### Option 2: Run with Docker

```bash
# Build the image
docker build -t lending-policy-assistant .

# Run the container
docker run -p 8000:8000 --env-file .env -v $(pwd)/data:/app/data lending-policy-assistant
```

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### 1. Upload Document

**Endpoint**: `POST /api/upload`

**Description**: Upload and process policy documents

**Request**:
```bash
curl -X POST "http://localhost:8000/api/upload" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@sample_policy.txt"
```

**Response**:
```json
{
  "message": "Document uploaded and processed successfully",
  "filename": "sample_policy.txt",
  "chunks_created": 15
}
```

### 2. Ask Question

**Endpoint**: `POST /api/ask`

**Description**: Ask questions about uploaded documents

**Request**:
```bash
curl -X POST "http://localhost:8000/api/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Can a borrower with late payment apply again?"
  }'
```

**Response**:
```json
{
  "question": "Can a borrower with late payment apply again?",
  "answer": "Yes, borrowers with late payment history can reapply after 6 months of consistent on-time payments. A letter of explanation must be provided for any late payments, and credit counseling may be required for applicants with severe late payment history.",
  "sources": ["sample_policy.txt"],
  "token_usage": {
    "prompt_tokens": 450,
    "completion_tokens": 65,
    "total_tokens": 515
  }
}
```

## Testing the API

### Method 1: Use the Python Test Script

```bash
python test_api.py
```

### Method 2: Use the HTML Frontend

1. Open `frontend.html` in your browser
2. Upload a policy document
3. Ask questions about the policy

### Method 3: Use cURL or Postman

See the API Endpoints section above for example cURL commands.

## Example Usage Flow

1. **Start the server**:
   ```bash
   python -m uvicorn app.main:app --reload
   ```

2. **Upload a policy document**:
   ```bash
   curl -X POST "http://localhost:8000/api/upload" \
     -F "file=@sample_policy.txt"
   ```

3. **Ask questions**:
   ```bash
   curl -X POST "http://localhost:8000/api/ask" \
     -H "Content-Type: application/json" \
     -d '{"question": "What is the minimum credit score required?"}'
   ```

## Logging

All interactions are logged with timestamps in the `logs/` directory:

- Questions received
- Retrieved context from documents
- AI-generated answers
- Token usage

Log files are named: `app_YYYYMMDD.log`

## Configuration

Edit `app/config.py` or set environment variables:

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `CHROMA_PERSIST_DIRECTORY`: Vector database storage location
- `LOG_DIRECTORY`: Log files location
- `UPLOAD_DIRECTORY`: Uploaded files location
- `CHUNK_SIZE`: Text chunk size for embeddings (default: 1000)
- `CHUNK_OVERLAP`: Overlap between chunks (default: 200)

## How It Works

1. **Document Upload**:
   - User uploads a policy document (.txt, .pdf, .docx)
   - System extracts text from the document
   - Text is split into chunks (1000 characters with 200 overlap)
   - Chunks are converted to embeddings using OpenAI
   - Embeddings are stored in ChromaDB

2. **Question Answering**:
   - User asks a question
   - Question is converted to an embedding
   - System searches ChromaDB for most relevant chunks (top 3)
   - Relevant chunks are passed as context to GPT-4
   - GPT-4 generates an answer based strictly on the context
   - If no relevant information found, returns: "Information not found in policy."

## Troubleshooting

### Issue: "OpenAI API key not found"
**Solution**: Make sure you've created a `.env` file with your API key

### Issue: "Module not found"
**Solution**: Activate virtual environment and reinstall dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "Port 8000 already in use"
**Solution**: Use a different port:
```bash
uvicorn app.main:app --port 8001
```

### Issue: ChromaDB errors
**Solution**: Delete the `data/chroma` directory and restart:
```bash
rm -rf data/chroma
```

## Advanced Features

### Multiple Document Support

The system supports uploading multiple documents. Each document is tracked separately, and the system will search across all uploaded documents when answering questions.

### Chat History (Optional Enhancement)

To add chat history, modify `app/services/llm_service.py` to maintain conversation context.

## Security Considerations

- Never commit `.env` file with real API keys
- Use environment variables in production
- Implement authentication for production deployments
- Validate and sanitize all file uploads
- Set file size limits for uploads

## Performance Optimization

- Adjust `chunk_size` and `chunk_overlap` based on your documents
- Increase `n_results` in vector search for more context
- Use GPT-3.5-turbo instead of GPT-4 for faster/cheaper responses
- Implement caching for frequently asked questions

## License

MIT License - Feel free to use and modify for your needs.

## Support

For issues or questions, please check:
1. This README
2. API documentation at `/docs`
3. Log files in `logs/` directory

## Future Enhancements

- [ ] User authentication and authorization
- [ ] Multi-user support with isolated document stores
- [ ] Support for more document formats (Excel, CSV)
- [ ] Advanced analytics dashboard
- [ ] Rate limiting and API key management
- [ ] Streaming responses for real-time answers
- [ ] Support for other LLM providers (Anthropic, Cohere)
- [ ] Document versioning and history

---

**Built with ❤️ using FastAPI, OpenAI, and ChromaDB**
