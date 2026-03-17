from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.utils.logger import logger

app = FastAPI(
    title="AI-Powered Lending Policy Assistant",
    description="Backend API for querying lending policy documents using AI",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router, prefix="/api", tags=["Policy Assistant"])

@app.get("/")
async def root():
    return {
        "message": "AI-Powered Lending Policy Assistant API",
        "endpoints": {
            "upload": "/api/upload",
            "ask": "/api/ask"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting AI-Powered Lending Policy Assistant API")
    uvicorn.run(app, host="0.0.0.0", port=8000)
