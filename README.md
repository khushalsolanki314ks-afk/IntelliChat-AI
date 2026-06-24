# 💬 IntelliChat-AI

> An intelligent, AI-powered conversational assistant built with NLP and Generative AI for real-time, context-aware interactions and seamless query resolution.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![React](https://img.shields.io/badge/React-18.0+-61DAFB.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.95+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Quick Start](#quick-start)
- [API Endpoints](#api-endpoints)
- [Usage Guide](#usage-guide)
- [Architecture](#architecture)
- [Dialog Flow](#dialog-flow)
- [Configuration](#configuration)
- [Advanced Features](#advanced-features)
- [Testing](#testing)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

---

## 📖 Overview

IntelliChat-AI is a sophisticated conversational AI system designed to provide intelligent, context-aware dialogue with users. The system combines natural language processing, machine learning, and generative AI to understand user intent, maintain conversation context, and deliver meaningful responses.

### Core Capabilities
- **Natural Language Understanding** — Parse and interpret user intents with high accuracy
- **Context Management** — Maintain conversation state across multiple interactions
- **Intelligent Response Generation** — Generate contextual, coherent responses
- **Multi-domain Support** — Handle various conversation topics and domains
- **Real-time Processing** — Deliver instant responses for seamless user experience

### Use Cases
- Customer Support Automation
- FAQ Resolution
- Knowledge Base Query Assistant
- Interactive Help System
- Personal Assistant for Task Management
- Educational Tutoring System

---

## ✨ Key Features

### 🧠 **Advanced NLP Engine**
- Intent recognition and entity extraction
- Semantic understanding and similarity matching
- Sentiment analysis and tone detection
- Multi-language support capabilities
- Context window management

### 🔄 **Conversation Management**
- Multi-turn dialogue handling
- Conversation history tracking
- Session persistence
- Context switching and topic management
- Fallback handling for unclear inputs

### 🤖 **Intelligent Response Generation**
- Template-based and generative responses
- Personalization based on user profile
- Response confidence scoring
- Multiple response variants for testing

### 📊 **Analytics & Monitoring**
- Conversation analytics and metrics
- User interaction tracking
- Query success/failure logging
- Performance monitoring dashboards

### 🔐 **Security & Privacy**
- User data encryption
- Session management
- Input validation and sanitization
- Conversation data isolation
- Rate limiting and abuse prevention

### 🎨 **Modern User Interface**
- React-based responsive frontend
- Real-time message updates
- Typing indicators and message status
- Chat history management
- User-friendly design

---

## 🛠️ Tech Stack

### Backend
- **Python 3.8+** — Core language
- **FastAPI** — REST API framework
- **spaCy** — NLP library for text processing
- **NLTK** — Natural language toolkit
- **scikit-learn** — Machine learning algorithms
- **Transformers (Hugging Face)** — Pre-trained NLP models
- **SQLAlchemy** — Database ORM
- **Pydantic** — Data validation

### Frontend
- **React 18.0+** — UI framework
- **Vite** — Build tool and development server
- **Axios** — HTTP client
- **CSS3** — Styling
- **JavaScript (ES6+)** — Client-side logic

### Database & Storage
- **SQLite/PostgreSQL** — Message and session storage
- **Redis** (optional) — Caching and session management

### Tools & Infrastructure
- **Git** — Version control
- **pytest** — Testing framework
- **Docker** — Containerization
- **Uvicorn** — ASGI server

---

## 📁 Project Structure

```
IntelliChat-AI/
├── backend/
│   ├── main.py                      # FastAPI application entry point
│   ├── core/
│   │   ├── config.py                # Configuration management
│   │   ├── security.py              # Authentication & security
│   │   └── logger.py                # Logging setup
│   ├── api/
│   │   ├── routes/
│   │   │   ├── chat.py              # Chat endpoints
│   │   │   ├── user.py              # User management
│   │   │   ├── conversation.py      # Conversation history
│   │   │   └── analytics.py         # Analytics endpoints
│   │   └── dependencies.py          # API dependencies
│   ├── models/
│   │   ├── user.py                  # User database model
│   │   ├── message.py               # Message model
│   │   ├── conversation.py          # Conversation model
│   │   └── schemas.py               # Pydantic schemas
│   ├── nlp/
│   │   ├── processor.py             # NLP text processing
│   │   ├── intent_classifier.py     # Intent recognition
│   │   ├── entity_extractor.py      # Entity extraction
│   │   └── embeddings.py            # Text embeddings
│   ├── services/
│   │   ├── chat_service.py          # Chat business logic
│   │   ├── response_generator.py    # Response generation
│   │   └── user_service.py          # User management service
│   ├── database/
│   │   ├── base.py                  # Database base class
│   │   ├── session.py               # Database session management
│   │   └── migrations/              # Database migrations
│   └── utils/
│       ├── helpers.py               # Utility functions
│       └── validators.py            # Input validators
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx                 # React entry point
│   │   ├── App.jsx                  # Main App component
│   │   ├── components/
│   │   │   ├── ChatWindow.jsx       # Chat interface
│   │   │   ├── MessageList.jsx      # Message display
│   │   │   ├── InputBox.jsx         # Message input
│   │   │   ├── Header.jsx           # Header component
│   │   │   └── Sidebar.jsx          # Sidebar navigation
│   │   ├── pages/
│   │   │   ├── Home.jsx             # Home page
│   │   │   ├── ChatPage.jsx         # Chat page
│   │   │   └── Settings.jsx         # Settings page
│   │   ├── services/
│   │   │   ├── api.js               # API communication
│   │   │   └── websocket.js         # WebSocket handling
│   │   ├── hooks/
│   │   │   └── useChat.js           # Custom hooks
│   │   ├── styles/
│   │   │   ├── App.css              # Main styles
│   │   │   └── components.css       # Component styles
│   │   └── utils/
│   │       └── helpers.js           # Frontend utilities
│   ├── public/                      # Static assets
│   ├── index.html                   # HTML entry point
│   ├── package.json                 # Dependencies
│   └── vite.config.js               # Vite configuration
│
├── tests/
│   ├── unit/
│   │   ├── test_nlp_processor.py
│   │   ├── test_intent_classifier.py
│   │   └── test_chat_service.py
│   ├── integration/
│   │   ├── test_api.py
│   │   └── test_database.py
│   └── conftest.py                  # Pytest configuration
│
├── docs/
│   ├── API.md                       # API documentation
│   ├── ARCHITECTURE.md              # System architecture
│   ├── DEPLOYMENT.md                # Deployment guide
│   └── DEVELOPMENT.md               # Development guide
│
├── docker/
│   ├── Dockerfile                   # Backend Docker image
│   ├── Dockerfile.frontend          # Frontend Docker image
│   └── docker-compose.yml           # Docker compose configuration
│
├── .env.example                     # Environment variables template
├── .gitignore                       # Git ignore rules
├── requirements.txt                 # Python dependencies
├── package.json                     # Node.js dependencies
├── LICENSE                          # MIT License
└── README.md                        # This file

```

---

## 🚀 Installation & Setup

### Prerequisites

- **Python 3.8 or higher**
- **Node.js 16.0 or higher**
- **npm or yarn**
- **Git**

### Step 1: Clone the Repository

```bash
git clone https://github.com/khushalsolanki314ks-afk/IntelliChat-AI.git
cd IntelliChat-AI
```

### Step 2: Backend Setup

#### Create Virtual Environment
```bash
python -m venv venv

# Activate on Linux/macOS:
source venv/bin/activate

# Activate on Windows:
venv\Scripts\activate
```

#### Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Configure Environment
Create a `.env` file in the backend directory:

```env
# API Configuration
API_HOST=localhost
API_PORT=8000
DEBUG=True

# Database
DATABASE_URL=sqlite:///./database.db
# Or PostgreSQL: postgresql://user:password@localhost/intellichat

# NLP Models
SPACY_MODEL=en_core_web_sm
USE_TRANSFORMERS=True
TRANSFORMER_MODEL=bert-base-uncased

# JWT Configuration
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Logging
LOG_LEVEL=INFO

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

### Step 3: Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Configure API endpoint in .env (if needed)
echo "VITE_API_URL=http://localhost:8000" > .env.local
```

### Step 4: Initialize Database

```bash
cd backend
python -c "from database.base import Base; from database.session import engine; Base.metadata.create_all(bind=engine)"
```

---

## ⚡ Quick Start

### Option 1: Manual Start

#### Terminal 1 - Backend
```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### Terminal 2 - Frontend
```bash
cd frontend
npm run dev
```

Visit: `http://localhost:5173`

### Option 2: Using Batch Scripts (Windows)

```bash
# Start both backend and frontend
./start_both.bat
```

### Option 3: Docker

```bash
# Build and run with Docker Compose
docker-compose up --build

# Then visit: http://localhost:3000
```

---

## 📡 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/auth/register` | Register new user |
| `POST` | `/api/auth/login` | User login |
| `POST` | `/api/auth/logout` | User logout |
| `POST` | `/api/auth/refresh` | Refresh access token |

### Chat
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/chat/send` | Send message to chatbot |
| `GET` | `/api/chat/history/{conversation_id}` | Get conversation history |
| `POST` | `/api/chat/create-conversation` | Start new conversation |
| `DELETE` | `/api/chat/conversation/{id}` | Delete conversation |

### User Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/user/profile` | Get user profile |
| `PUT` | `/api/user/profile` | Update user profile |
| `GET` | `/api/user/conversations` | List user conversations |
| `DELETE` | `/api/user/account` | Delete user account |

### Analytics
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/analytics/stats` | Get chat statistics |
| `GET` | `/api/analytics/intent-distribution` | Intent analytics |
| `GET` | `/api/analytics/response-time` | Response time metrics |

### Health & Status
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | API health check |
| `GET` | `/api/status` | System status |

---

## 📚 Usage Guide

### Basic Chat Usage

```bash
# Start a new conversation
curl -X POST "http://localhost:8000/api/chat/create-conversation" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json"

# Send a message
curl -X POST "http://localhost:8000/api/chat/send" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "conversation_id": "conv_123",
    "message": "What is machine learning?",
    "user_id": "user_456"
  }'

# Response:
{
  "message_id": "msg_789",
  "response": "Machine learning is a subset of artificial intelligence...",
  "confidence": 0.95,
  "intent": "informational_query",
  "entities": ["machine learning", "artificial intelligence"]
}
```

### Python Client Example

```python
import requests

# Initialize client
BASE_URL = "http://localhost:8000"
headers = {"Authorization": "Bearer YOUR_TOKEN"}

# Send message
response = requests.post(
    f"{BASE_URL}/api/chat/send",
    json={
        "conversation_id": "conv_123",
        "message": "Tell me about AI",
        "user_id": "user_456"
    },
    headers=headers
)

result = response.json()
print(f"Response: {result['response']}")
print(f"Confidence: {result['confidence']}")
```

---

## 🏗️ Architecture

### System Architecture

```
┌─────────────────────────────────────────────────────┐
│              Frontend (React + Vite)                │
│        Chat UI, Message Display, User Input         │
└──────────────────────┬──────────────────────────────┘
                       │ HTTP/WebSocket
                       ▼
┌─────────────────────────────────────────────────────┐
│           FastAPI Backend (Python)                  │
│  ┌─────────────────────────────────────────────┐   │
│  │         API Routes & Endpoints               │   │
│  └──────────────────┬──────────────────────────┘   │
│                     │                               │
│  ┌──────────────────┴────────────────────────────┐ │
│  │        Authentication & Authorization         │ │
│  └──────────────────┬────────────────────────────┘ │
│                     │                               │
│  ┌──────────────────┴────────────────────────────┐ │
│  │      Business Logic & Chat Service           │ │
│  └──────────────────┬────────────────────────────┘ │
│                     │                               │
│  ┌──────────────────┴────────────────────────────┐ │
│  │         NLP Pipeline                          │ │
│  │  ┌──────────────────────────────────────────┐ │ │
│  │  │  Text Processing → Intent → Entity       │ │ │
│  │  │  Extraction → Response Generation        │ │ │
│  │  └──────────────────────────────────────────┘ │ │
│  └──────────────────┬────────────────────────────┘ │
│                     │                               │
└─────────────────────┼───────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
    ┌────────┐   ┌────────┐   ┌──────────┐
    │Database│   │  Cache │   │ NLP      │
    │SQLite/ │   │ Redis  │   │ Models   │
    │PgSQL   │   │(opt)   │   │ (spaCy)  │
    └────────┘   └────────┘   └──────────┘
```

### Data Flow

```
User Input
    │
    ▼
┌─────────────────────┐
│  Input Validation   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Text Preprocessing │
│  (Tokenization)     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Intent Detection   │
│  (Classification)   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Entity Extraction  │
│  (NER)              │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Context Retrieval  │
│  (History/KB)       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Response Selection │
│  or Generation      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Response Ranking   │
│  (Confidence Score) │
└──────────┬──────────┘
           │
           ▼
    User Response
```

---

## 🎯 Dialog Flow

The system handles multi-turn conversations through intelligent context management:

```
1. User sends message
                ↓
2. System processes intent & entities
                ↓
3. Retrieves conversation context
                ↓
4. Selects response strategy
   ├─ Template-based response
   ├─ Generated response
   └─ Knowledge base lookup
                ↓
5. Generates/selects response
                ↓
6. Ranks by confidence score
                ↓
7. Returns to user
                ↓
8. Updates conversation history
```

---

## ⚙️ Configuration

### Key Configuration Options

**Backend Configuration (`backend/.env`)**
```env
# API Settings
API_HOST=localhost
API_PORT=8000
DEBUG=False  # Set to False for production

# Database
DATABASE_URL=postgresql://user:pass@localhost/intellichat
DB_POOL_SIZE=20

# NLP Configuration
MIN_CONFIDENCE_THRESHOLD=0.6
INTENT_CONFIDENCE_THRESHOLD=0.7

# Response Generation
MAX_RESPONSE_LENGTH=500
RESPONSE_TIMEOUT=30

# Rate Limiting
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW=60

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/app.log
```

**Frontend Configuration (`frontend/.env.local`)**
```env
VITE_API_URL=http://localhost:8000
VITE_APP_NAME=IntelliChat
VITE_MAX_MESSAGE_LENGTH=1000
VITE_AUTO_SCROLL=true
```

---

## 🚀 Advanced Features

### 1. **Intent Classification**
Sophisticated intent recognition using machine learning models:
- Question answering
- Command execution
- Information request
- Greeting/farewell
- Sentiment-based responses

### 2. **Entity Recognition**
Extract key information from user input:
- Named entities (people, places, organizations)
- Date/time expressions
- Product names
- Custom domain entities

### 3. **Conversation Context**
Maintains conversation state:
- Multi-turn dialogue support
- Reference resolution
- Topic tracking
- User preference learning

### 4. **Response Generation**
Multiple response strategies:
- Template-based responses
- Retrieval-based responses
- Generative models
- Hybrid approaches

### 5. **Analytics & Insights**
Comprehensive conversation analytics:
- Intent distribution
- User satisfaction metrics
- Response time analysis
- Common queries and patterns

---

## 🧪 Testing

### Run Unit Tests

```bash
cd backend
pytest tests/unit -v

# With coverage
pytest tests/unit --cov=backend --cov-report=html
```

### Run Integration Tests

```bash
pytest tests/integration -v
```

### Run All Tests

```bash
pytest tests/ -v --cov=backend
```

### Frontend Testing (if configured)

```bash
cd frontend
npm run test
```

### Load Testing

```bash
pip install locust

locust -f tests/load_test.py --host=http://localhost:8000
```

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

### Reporting Issues
1. Check existing issues first
2. Provide clear, detailed description
3. Include steps to reproduce
4. Add relevant logs and screenshots

### Submitting Changes
1. Fork the repository
2. Create feature branch: `git checkout -b feature/feature-name`
3. Commit changes: `git commit -m 'Add feature'`
4. Push to branch: `git push origin feature/feature-name`
5. Create Pull Request

### Code Guidelines
- Follow PEP 8 for Python
- Add docstrings to functions
- Write unit tests for new features
- Update documentation
- Use meaningful commit messages

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📧 Contact

**Author**: Khushal Solanki  
**GitHub**: [@khushalsolanki314ks-afk](https://github.com/khushalsolanki314ks-afk)

### Support & Feedback
- 🐛 Report bugs via GitHub Issues
- 💡 Suggest features via GitHub Discussions
- 📖 Check documentation in `/docs` folder
- 🚀 See deployment guide in `DEPLOYMENT.md`

---

## 🙏 Acknowledgments

- spaCy NLP library
- Hugging Face Transformers
- FastAPI framework
- React and Vite community
- Open source community for inspiration

---

**Last Updated**: June 2026  
**Version**: 1.0.0  
**Status**: Active Development
