# Getting Started - For Beginners 🚀

This guide will help you get the AI-Powered Lending Policy Assistant running, even if you're new to Python or APIs.

## What You Need

### 1. Python
- **What**: Programming language
- **Version**: 3.11 or higher
- **Download**: https://www.python.org/downloads/
- **Check if installed**: Open terminal/command prompt and type: `python --version`

### 2. OpenAI API Key
- **What**: Access key for OpenAI's GPT-4
- **Get it**: https://platform.openai.com/api-keys
- **Cost**: Pay-as-you-go (very affordable for testing)
- **Note**: You'll need to add a payment method to OpenAI

### 3. Text Editor (Optional)
- **What**: To edit the .env file
- **Options**: Notepad (Windows), TextEdit (Mac), VS Code, Sublime Text
- **Not required**: You can use any text editor

## Step-by-Step Setup

### Step 1: Check Python Installation

Open your terminal/command prompt:

**Windows**: Press `Win + R`, type `cmd`, press Enter
**Mac**: Press `Cmd + Space`, type `terminal`, press Enter
**Linux**: Press `Ctrl + Alt + T`

Type this command:
```bash
python --version
```

You should see something like: `Python 3.11.0`

If you see an error, download and install Python from python.org

### Step 2: Navigate to Project Folder

In your terminal, go to the project folder:

**Windows**:
```bash
cd "e:\1. Task\Current\AI-Powered Lending Policy Assistant"
```

**Mac/Linux**:
```bash
cd "/path/to/AI-Powered Lending Policy Assistant"
```

### Step 3: Create .env File

1. Find the file named `.env.example` in the project folder
2. Make a copy of it
3. Rename the copy to `.env` (just `.env`, no `.example`)

**Windows Command**:
```bash
copy .env.example .env
```

**Mac/Linux Command**:
```bash
cp .env.example .env
```

### Step 4: Add Your OpenAI API Key

1. Open the `.env` file with any text editor
2. Find this line:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```
3. Replace `your_openai_api_key_here` with your actual API key
4. It should look like:
   ```
   OPENAI_API_KEY=sk-proj-abc123xyz...
   ```
5. Save the file

**Important**: Keep this key secret! Don't share it with anyone.

### Step 5: Run the Application

Now the easy part! Just run the startup script:

**Windows**:
```bash
run.bat
```

**Mac/Linux**:
```bash
chmod +x run.sh
./run.sh
```

The script will:
- Create a virtual environment (isolated Python space)
- Install all required packages
- Start the server

You'll see messages like:
```
Creating virtual environment...
Checking dependencies...
Starting server...
Server will be available at: http://localhost:8000
```

### Step 6: Test the API

Once the server is running, you have 3 easy ways to test it:

#### Option A: Use the Web Interface (Easiest!)

1. Open your web browser
2. Find the file `frontend.html` in the project folder
3. Double-click it to open in browser
4. You'll see a nice interface with:
   - Upload section (to upload documents)
   - Question section (to ask questions)

#### Option B: Use the API Documentation

1. Open your web browser
2. Go to: http://localhost:8000/docs
3. You'll see interactive API documentation
4. Click on any endpoint to try it

#### Option C: Use the Test Script

1. Open a NEW terminal (keep the server running in the first one)
2. Navigate to the project folder
3. Run:
   ```bash
   python test_api.py
   ```

## Your First Test

Let's upload a document and ask a question!

### Using the Web Interface (frontend.html):

1. **Upload a Document**:
   - Click the upload area
   - Select `sample_policy.txt` from the project folder
   - Click "Upload Document"
   - Wait for success message

2. **Ask a Question**:
   - Type in the question box: "Can a borrower with late payment apply again?"
   - Click "Get Answer"
   - See the AI's response!

### Using the API Documentation (http://localhost:8000/docs):

1. **Upload a Document**:
   - Click on `POST /api/upload`
   - Click "Try it out"
   - Click "Choose File" and select `sample_policy.txt`
   - Click "Execute"
   - See the response below

2. **Ask a Question**:
   - Click on `POST /api/ask`
   - Click "Try it out"
   - In the request body, type:
     ```json
     {
       "question": "Can a borrower with late payment apply again?"
     }
     ```
   - Click "Execute"
   - See the AI's answer!

## Understanding the Response

When you ask a question, you'll get a response like this:

```json
{
  "question": "Can a borrower with late payment apply again?",
  "answer": "Yes, borrowers with late payment history can reapply after 6 months of consistent on-time payments...",
  "sources": ["sample_policy.txt"],
  "token_usage": {
    "prompt_tokens": 450,
    "completion_tokens": 65,
    "total_tokens": 515
  }
}
```

**What this means**:
- `question`: Your question (echoed back)
- `answer`: The AI's answer based on the document
- `sources`: Which document(s) the answer came from
- `token_usage`: How much of the API was used (for cost tracking)

## Common Questions

### Q: How much does this cost?
**A**: OpenAI charges per token (word-ish):
- Embeddings: ~$0.0001 per 1,000 tokens
- GPT-4: ~$0.03-0.06 per 1,000 tokens
- For testing with the sample document: Less than $0.10

### Q: Can I use my own documents?
**A**: Yes! Upload any .txt, .pdf, or .docx file with your policies.

### Q: What if I get an error?
**A**: Check these:
1. Is your OpenAI API key correct in .env?
2. Do you have internet connection?
3. Is the server still running?
4. Check the logs folder for error details

### Q: How do I stop the server?
**A**: In the terminal where the server is running, press `Ctrl + C`

### Q: Can I change the port?
**A**: Yes! Edit `run.bat` or `run.sh` and change `8000` to another number.

### Q: Where are the logs?
**A**: In the `logs/` folder. Open the latest file to see all interactions.

## Troubleshooting

### Error: "python: command not found"
**Solution**: Install Python from python.org

### Error: "OpenAI API key not found"
**Solution**: Make sure you created .env file and added your API key

### Error: "Port 8000 already in use"
**Solution**: Another program is using that port. Either:
- Stop the other program
- Change the port in run.bat/run.sh

### Error: "Module not found"
**Solution**: The dependencies didn't install. Try:
```bash
pip install -r requirements.txt
```

### Error: "Permission denied" (Mac/Linux)
**Solution**: Make the script executable:
```bash
chmod +x run.sh
```

## Next Steps

Once you have it running:

1. **Upload Your Own Documents**:
   - Create or find your policy documents
   - Upload them through the web interface
   - Ask questions about them

2. **Explore the Code**:
   - Look at `app/main.py` to see the API setup
   - Check `app/services/llm_service.py` to see how AI works
   - Read `app/services/vector_db.py` to understand embeddings

3. **Customize**:
   - Change the prompt in `llm_service.py`
   - Adjust chunk size in `config.py`
   - Add new endpoints in `routes.py`

4. **Deploy**:
   - Use Docker for easy deployment
   - Deploy to cloud (AWS, Google Cloud, Azure)
   - Share with your team

## Getting Help

If you're stuck:

1. **Read the docs**:
   - README.md - Full documentation
   - QUICKSTART.md - Quick reference
   - ARCHITECTURE.md - How it works

2. **Check the logs**:
   - Look in `logs/` folder
   - Find the latest log file
   - See what errors occurred

3. **Test step by step**:
   - Can you access http://localhost:8000?
   - Can you see the docs at http://localhost:8000/docs?
   - Does the health check work at http://localhost:8000/health?

## Tips for Success

1. **Start Simple**: Use the sample document first
2. **Check Logs**: Always check logs when something goes wrong
3. **Test Often**: Test after each document upload
4. **Monitor Costs**: Check your OpenAI usage dashboard
5. **Keep Learning**: Read the code comments to understand how it works

## Congratulations! 🎉

You now have a working AI-powered document assistant!

You can:
- ✅ Upload policy documents
- ✅ Ask questions about them
- ✅ Get AI-powered answers
- ✅ Track all interactions in logs

**Enjoy exploring your AI assistant!** 🚀

---

**Need more help?** Check out:
- README.md for detailed documentation
- ARCHITECTURE.md to understand the system
- The code comments for implementation details
