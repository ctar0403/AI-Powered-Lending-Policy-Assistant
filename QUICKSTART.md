QUICK START GUIDE
=================

Follow these steps to get the AI-Powered Lending Policy Assistant running in 5 minutes:

STEP 1: Install Python
-----------------------
Make sure you have Python 3.11 or higher installed.
Check with: python --version

STEP 2: Set Up Environment
---------------------------
1. Open terminal/command prompt in the project directory
2. Copy .env.example to .env:
   
   Windows:
   copy .env.example .env
   
   Linux/Mac:
   cp .env.example .env

3. Edit .env and add your OpenAI API key:
   OPENAI_API_KEY=sk-your-actual-key-here

STEP 3: Run the Application
----------------------------
Windows:
   run.bat

Linux/Mac:
   chmod +x run.sh
   ./run.sh

The script will:
- Create a virtual environment
- Install all dependencies
- Start the server at http://localhost:8000

STEP 4: Test the API
---------------------
Option A - Use the Web Interface:
   Open frontend.html in your browser

Option B - Use the Test Script:
   python test_api.py

Option C - Use the API Documentation:
   Visit http://localhost:8000/docs

EXAMPLE WORKFLOW
----------------
1. Upload the sample policy document:
   - Open http://localhost:8000/docs
   - Try POST /api/upload
   - Upload sample_policy.txt

2. Ask a question:
   - Try POST /api/ask
   - Question: "Can a borrower with late payment apply again?"

3. Check the logs:
   - Look in logs/ directory for detailed interaction logs

TROUBLESHOOTING
---------------
Problem: "OpenAI API key not found"
Solution: Make sure you created .env file with valid API key

Problem: "Port already in use"
Solution: Change port in run.bat/run.sh or stop other services

Problem: Dependencies installation fails
Solution: Upgrade pip: python -m pip install --upgrade pip

NEED HELP?
----------
- Read the full README.md for detailed documentation
- Check API docs at http://localhost:8000/docs
- Review logs in logs/ directory

WHAT'S INCLUDED
---------------
✓ FastAPI backend with two endpoints (/upload, /ask)
✓ OpenAI GPT-4 integration
✓ ChromaDB vector database (local)
✓ Support for .txt, .pdf, .docx files
✓ Comprehensive logging with timestamps
✓ Sample policy document for testing
✓ Simple HTML frontend
✓ Docker support
✓ API test scripts

NEXT STEPS
----------
1. Upload your own policy documents
2. Customize the prompts in app/services/llm_service.py
3. Adjust chunk size in app/config.py
4. Deploy using Docker for production

Enjoy using the AI-Powered Lending Policy Assistant! 🚀
