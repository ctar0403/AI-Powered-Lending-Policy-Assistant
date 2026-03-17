# System Architecture

## Overview

The AI-Powered Lending Policy Assistant is built using a modular architecture with clear separation of concerns.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                             │
├─────────────────────────────────────────────────────────────────┤
│  • Web Browser (frontend.html)                                   │
│  • cURL / Postman                                                │
│  • Python Test Script (test_api.py)                             │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/REST
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API LAYER (FastAPI)                         │
├─────────────────────────────────────────────────────────────────┤
│  app/main.py          - FastAPI application & middleware         │
│  app/api/routes.py    - Endpoint handlers (/upload, /ask)       │
│  app/models/schemas.py - Request/Response models                 │
└────────────┬───────────────────────────────┬────────────────────┘
             │                               │
             ▼                               ▼
┌────────────────────────┐      ┌──────────────────────────┐
│   DOCUMENT PROCESSOR   │      │     LLM SERVICE          │
├────────────────────────┤      ├──────────────────────────┤
│ • Extract text from    │      │ • OpenAI GPT-4 API       │
│   .txt, .pdf, .docx    │      │ • Prompt engineering     │
│ • Split into chunks    │      │ • Answer generation      │
│ • Text preprocessing   │      │ • Token tracking         │
└────────┬───────────────┘      └──────────┬───────────────┘
         │                                  │
         ▼                                  │
┌────────────────────────┐                 │
│   VECTOR DATABASE      │◄────────────────┘
├────────────────────────┤
│ • ChromaDB (local)     │
│ • OpenAI Embeddings    │
│ • Semantic search      │
│ • Persistent storage   │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐      ┌──────────────────────────┐
│   STORAGE LAYER        │      │     LOGGING SYSTEM       │
├────────────────────────┤      ├──────────────────────────┤
│ • data/chroma/         │      │ • Timestamped logs       │
│ • uploads/             │      │ • Query tracking         │
│                        │      │ • Token usage logs       │
└────────────────────────┘      └──────────────────────────┘
```

## Component Details

### 1. API Layer (FastAPI)

**File**: `app/main.py`, `app/api/routes.py`

**Responsibilities**:
- Handle HTTP requests
- Validate input data
- Route requests to appropriate services
- Return formatted responses
- CORS handling

**Endpoints**:
- `POST /api/upload` - Document upload and processing
- `POST /api/ask` - Question answering
- `GET /health` - Health check
- `GET /` - API information

### 2. Document Processor

**File**: `app/services/document_processor.py`

**Responsibilities**:
- Extract text from multiple file formats
- Split text into chunks for embeddings
- Handle different encodings
- Error handling for corrupted files

**Supported Formats**:
- `.txt` - Plain text files
- `.pdf` - PDF documents (using pypdf)
- `.docx` - Word documents (using python-docx)

**Chunking Strategy**:
- Chunk size: 1000 characters
- Overlap: 200 characters
- Uses RecursiveCharacterTextSplitter from LangChain

### 3. Vector Database

**File**: `app/services/vector_db.py`

**Responsibilities**:
- Generate embeddings using OpenAI
- Store embeddings in ChromaDB
- Perform semantic similarity search
- Manage document metadata

**Technology**:
- ChromaDB (persistent, local)
- OpenAI text-embedding-ada-002
- Cosine similarity for search

**Storage**:
- Persistent storage in `data/chroma/`
- Metadata includes source filename and chunk ID

### 4. LLM Service

**File**: `app/services/llm_service.py`

**Responsibilities**:
- Interact with OpenAI GPT-4 API
- Construct prompts with context
- Enforce strict document-based answers
- Track token usage

**Key Features**:
- System prompt enforces no hallucination
- Low temperature (0.1) for deterministic answers
- Returns "Information not found in policy." when no context
- Tracks prompt, completion, and total tokens

### 5. Configuration Management

**File**: `app/config.py`

**Responsibilities**:
- Load environment variables
- Provide default values
- Centralized configuration

**Settings**:
- OpenAI API key
- Directory paths
- Chunk size and overlap
- Model selection

### 6. Logging System

**File**: `app/utils/logger.py`

**Responsibilities**:
- Log all queries and responses
- Track token usage
- Timestamp all events
- Both file and console logging

**Log Format**:
```
TIMESTAMP: 2024-01-15T10:30:45
QUESTION: Can a borrower with late payment apply again?
RETRIEVED CONTEXT: [relevant chunks]
ANSWER: [AI-generated answer]
TOKEN USAGE: {prompt: 450, completion: 65, total: 515}
```

## Data Flow

### Upload Flow

```
1. User uploads document
   ↓
2. API validates file type
   ↓
3. Document Processor extracts text
   ↓
4. Text is split into chunks
   ↓
5. Chunks are embedded (OpenAI)
   ↓
6. Embeddings stored in ChromaDB
   ↓
7. Success response returned
```

### Query Flow

```
1. User asks question
   ↓
2. Question is embedded (OpenAI)
   ↓
3. Vector DB searches for similar chunks
   ↓
4. Top 3 relevant chunks retrieved
   ↓
5. Chunks passed as context to LLM
   ↓
6. LLM generates answer
   ↓
7. Answer, sources, and tokens logged
   ↓
8. Response returned to user
```

## Technology Stack

### Backend Framework
- **FastAPI**: Modern, fast web framework
- **Uvicorn**: ASGI server
- **Pydantic**: Data validation

### AI/ML
- **OpenAI GPT-4**: Language model
- **OpenAI Embeddings**: text-embedding-ada-002
- **LangChain**: Text processing utilities

### Vector Database
- **ChromaDB**: Local vector database
- Persistent storage
- Cosine similarity search

### Document Processing
- **pypdf**: PDF text extraction
- **python-docx**: Word document processing
- **RecursiveCharacterTextSplitter**: Intelligent chunking

### Utilities
- **python-dotenv**: Environment management
- **tiktoken**: Token counting
- **logging**: Built-in Python logging

## Security Considerations

1. **API Key Management**
   - Stored in `.env` file (not committed)
   - Loaded via environment variables
   - Never exposed in responses

2. **File Upload Security**
   - File type validation
   - Size limits (configurable)
   - Stored in isolated directory

3. **Input Validation**
   - Pydantic models validate all inputs
   - Type checking enforced
   - SQL injection not applicable (no SQL)

4. **CORS**
   - Configurable CORS middleware
   - Can be restricted in production

## Scalability Considerations

### Current Architecture (Single Instance)
- Suitable for: Small teams, prototypes, demos
- Limitations: Single server, local storage

### Scaling Options

1. **Horizontal Scaling**
   - Deploy multiple API instances
   - Use load balancer
   - Shared vector database

2. **Database Scaling**
   - Switch to Pinecone/Weaviate (cloud)
   - Distributed vector search
   - Better for large document sets

3. **Caching Layer**
   - Redis for frequent queries
   - Reduce LLM API calls
   - Lower costs

4. **Async Processing**
   - Queue for document uploads
   - Background processing
   - Better user experience

## Deployment Options

### 1. Local Development
```bash
python -m uvicorn app.main:app --reload
```

### 2. Docker Container
```bash
docker-compose up
```

### 3. Cloud Deployment
- AWS ECS/Fargate
- Google Cloud Run
- Azure Container Instances
- Heroku

### 4. Kubernetes
- Scalable deployment
- Auto-scaling
- Load balancing

## Monitoring and Observability

### Current Implementation
- File-based logging
- Token usage tracking
- Error logging

### Production Recommendations
- Application Performance Monitoring (APM)
- Centralized logging (ELK stack)
- Metrics (Prometheus + Grafana)
- Alerting (PagerDuty, Slack)

## Future Enhancements

1. **Authentication & Authorization**
   - JWT tokens
   - User management
   - Role-based access

2. **Multi-tenancy**
   - Isolated document stores per user
   - Quota management
   - Usage tracking

3. **Advanced Features**
   - Streaming responses
   - Chat history
   - Document versioning
   - Batch processing

4. **Performance**
   - Response caching
   - Query optimization
   - Async document processing

5. **Analytics**
   - Usage dashboard
   - Popular queries
   - Cost tracking

## Cost Optimization

### OpenAI API Costs
- Embeddings: ~$0.0001 per 1K tokens
- GPT-4: ~$0.03 per 1K tokens (input)
- GPT-4: ~$0.06 per 1K tokens (output)

### Optimization Strategies
1. Use GPT-3.5-turbo for cheaper responses
2. Cache frequent queries
3. Optimize chunk size to reduce embeddings
4. Implement rate limiting
5. Use smaller context windows

## Maintenance

### Regular Tasks
- Monitor log files
- Clean up old uploads
- Update dependencies
- Backup vector database
- Review API usage

### Updates
- Keep OpenAI SDK updated
- Update FastAPI and dependencies
- Security patches
- Model upgrades (GPT-4 → GPT-5)

---

**Last Updated**: January 2024
