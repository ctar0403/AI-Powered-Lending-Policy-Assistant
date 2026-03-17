import logging
import os
from datetime import datetime
from app.config import settings

# Create logs directory if it doesn't exist
os.makedirs(settings.log_directory, exist_ok=True)

# Configure logging
log_filename = os.path.join(
    settings.log_directory, 
    f"app_{datetime.now().strftime('%Y%m%d')}.log"
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_filename),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def log_question_answer(question: str, context: str, answer: str, token_usage: dict = None):
    """Log question, retrieved context, answer, and token usage"""
    log_entry = f"""
    ========== NEW QUERY ==========
    TIMESTAMP: {datetime.now().isoformat()}
    QUESTION: {question}
    RETRIEVED CONTEXT: {context}
    ANSWER: {answer}
    TOKEN USAGE: {token_usage if token_usage else 'N/A'}
    ===============================
    """
    logger.info(log_entry)
