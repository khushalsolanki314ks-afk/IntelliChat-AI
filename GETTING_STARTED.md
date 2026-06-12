# CapitalAI - Quick Start Guide 🚀

Get **CapitalAI** up and running in 5 minutes!

---

## 📋 Prerequisites

Make sure you have installed:
- **Python 3.10+** - [Download](https://www.python.org/downloads/)
- **Node.js 16+** - [Download](https://nodejs.org/)
- **Git** - [Download](https://git-scm.com/)
- **Gemini API Key** - [Get Free](https://makersuite.google.com/app/apikey)

Check installations:
```bash
python --version    # Should show 3.10+
node --version     # Should show 16+
npm --version      # Should be included with Node
git --version      # Should show git version
```

---

## 🔧 Installation (5 minutes)

### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/CapitalAI.git
cd CapitalAI
```

### Step 2: Setup Backend
```bash
# Create Python virtual environment
python -m venv env

# Activate environment
# On Windows:
env\Scripts\activate
# On macOS/Linux:
source env/bin/activate

# Install Python dependencies
pip install -r backend/requirements.txt

# Create .env file with your API key
cd backend
# Create .env and add:
# GEMINI_API_KEY=your_actual_api_key_here
echo "GEMINI_API_KEY=your_api_key_here" > .env
cd ..
```

### Step 3: Setup Frontend
```bash
cd frontend
npm install
```

---

## 🚀 Running CapitalAI

### Option A: Run Both Simultaneously (Recommended)
```bash
# From project root, ensure venv is activated
npm install -g concurrently  # One-time setup

npm run dev
# Opens browser at http://localhost:5173
# Backend running at http://localhost:8000
```

### Option B: Run Separately

**Terminal 1 - Backend:**
```bash
# From project root
source env/bin/activate  # or env\Scripts\activate on Windows
cd backend
python -m uvicorn api_server.main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
# From project root
cd frontend
npm run dev
```

---

## 🎯 First Steps

### 1. Verify Installation
```
✅ Backend health: http://localhost:8000/health
✅ API docs: http://localhost:8000/docs (Swagger UI)
✅ Frontend: http://localhost:5173
```

### 2. Test the Chatbot
Go to http://localhost:5173 and ask:
- "What is compound interest?"
- "How should I start investing?"
- "What's the difference between stocks and bonds?"

### 3. Explore API Documentation
Visit http://localhost:8000/docs to see all available endpoints

---

## 🔑 Getting Your API Key

### Free Tier (100 requests/minute):
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click **"Create API Key"**
3. Copy the key
4. Paste into `backend/.env`:
   ```
   GEMINI_API_KEY=AIzaSy...your_key...
   ```

**Note**: Free tier is sufficient for development and testing!

---

## 📁 Project Structure

```
CapitalAI/
├── backend/                    # Python FastAPI backend
│   ├── api_server/
│   │   ├── main.py            # FastAPI app
│   │   ├── rag_system.py      # RAG implementation
│   │   ├── finance_knowledge_base.py
│   │   └── auth.py            # Authentication
│   ├── requirements.txt        # Python dependencies
│   └── .env                    # API keys (create this)
│
├── frontend/                   # React + Vite frontend
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── README_CAPITALAI.md         # Full documentation
├── CONTRIBUTING.md             # Contributing guide
├── DISCLAIMERS.md             # Legal disclaimers
├── LICENSE                     # MIT License
└── .env.example               # Environment template
```

---

## 🧪 Testing the RAG System

### Test Query Examples
```
1. "What are the best index funds?"
2. "How do I calculate my retirement needs?"
3. "Explain the difference between ETFs and mutual funds"
4. "What are the risks of real estate investing?"
5. "How does dollar-cost averaging work?"
```

### API Testing (with curl)
```bash
# Chat endpoint
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "What is stock market diversification?"}'

# Health check
curl http://localhost:8000/health

# API documentation
# Open: http://localhost:8000/docs
```

---

## 🐛 Troubleshooting

### Problem: "Module not found: rag_system"
**Solution**: Ensure you're in the backend directory and Python path is set:
```bash
cd backend
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
python -m uvicorn api_server.main:app --reload
```

### Problem: "GEMINI_API_KEY is missing"
**Solution**: Create `backend/.env` with your API key:
```bash
cd backend
echo "GEMINI_API_KEY=your_actual_key_here" > .env
```

### Problem: Port 8000 already in use
**Solution**: Use a different port:
```bash
python -m uvicorn api_server.main:app --reload --port 8001
```

### Problem: Frontend can't connect to backend
**Solution**: Check CORS settings in `backend/api_server/main.py`:
```python
CORS_ORIGINS = ["http://localhost:5173", ...]  # Add your frontend URL
```

### Problem: "npm: command not found"
**Solution**: Install Node.js from https://nodejs.org/

---

## 📚 Next Steps

### Explore Features
- [ ] Read [README_CAPITALAI.md](./README_CAPITALAI.md)
- [ ] Check [API Documentation](http://localhost:8000/docs)
- [ ] Review [Architecture](./docs/ARCHITECTURE.md)

### Try Advanced Features
- [ ] Upload a financial document
- [ ] Ask complex financial questions
- [ ] Explore RAG retrieval with `/api/search`
- [ ] View analytics at `/api/analytics`

### Customize
- [ ] Add your own financial knowledge
- [ ] Modify frontend styling
- [ ] Adjust RAG parameters
- [ ] Fine-tune LLM responses

### Contribute
- [ ] Read [CONTRIBUTING.md](./CONTRIBUTING.md)
- [ ] Fix issues or add features
- [ ] Submit pull requests
- [ ] Share improvements!

---

## 🆘 Need Help?

### Resources
- 📖 [Full Documentation](./README_CAPITALAI.md)
- 🔧 [Troubleshooting Guide](./docs/TROUBLESHOOTING.md)
- 💬 [GitHub Discussions](https://github.com/yourusername/CapitalAI/discussions)
- 🐛 [Report Issues](https://github.com/yourusername/CapitalAI/issues)

### Communities
- **FastAPI**: https://fastapi.tiangolo.com/
- **React**: https://react.dev/
- **LangChain**: https://python.langchain.com/

---

## ⭐ Quick Tips

1. **Hot Reload**: Both frontend and backend reload on file changes
2. **API Docs**: Swagger UI is your friend - use `/docs` endpoint
3. **CORS Issues**: Check allowed origins in backend
4. **Performance**: RAG system slower on first query (caching after)
5. **GPU**: If available, embeddings run faster

---

## 🎉 Success Checklist

- [ ] Python and Node.js installed
- [ ] Repository cloned
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] `.env` file created with API key
- [ ] Backend running at localhost:8000
- [ ] Frontend running at localhost:5173
- [ ] Chatbot responding to queries
- [ ] Documentation reviewed

---

<div align="center">

**You're all set! Happy learning with CapitalAI! 🚀💰**

[← Back to README](./README_CAPITALAI.md)

</div>
