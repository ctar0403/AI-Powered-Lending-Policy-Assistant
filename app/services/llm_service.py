from openai import OpenAI
from typing import Tuple, Optional
from app.config import settings
from app.utils.logger import logger

class LLMService:
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = "gpt-4"
        
        # System prompt to enforce strict document-based answers
        self.system_prompt = """You are a lending policy assistant. Your role is to answer questions STRICTLY based on the provided policy document context.

IMPORTANT RULES:
1. Answer ONLY using information from the provided context
2. Do NOT use your general knowledge or make assumptions
3. Do NOT add information that is not in the context
4. If the answer is not found in the provided context, you MUST respond with exactly: "Information not found in policy."
5. Be precise and cite relevant parts of the policy when answering
6. Keep answers concise and professional"""
    
    def generate_answer(self, question: str, context: str) -> Tuple[str, Optional[dict]]:
        """Generate answer using OpenAI GPT-4 based on context"""
        try:
            # Check if context is empty
            if not context or context.strip() == "":
                return "Information not found in policy.", None
            
            # Create user prompt with context
            user_prompt = f"""Context from policy documents:
{context}

Question: {question}

Answer based strictly on the context above:"""
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.1,  # Low temperature for more deterministic answers
                max_tokens=500
            )
            
            answer = response.choices[0].message.content
            
            # Extract token usage
            token_usage = {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
            
            logger.info(f"Generated answer with {token_usage['total_tokens']} tokens")
            return answer, token_usage
        
        except Exception as e:
            logger.error(f"Error generating answer: {str(e)}")
            raise
