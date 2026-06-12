from fastapi import FastAPI, HTTPException, UploadFile, File, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, List, Optional
from datetime import datetime
import os
import re
from dotenv import load_dotenv
import sys
import logging

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from auth import (
    Token, TokenData, LoginRequest, SendOTPRequest, VerifyOTPRequest,
    verify_password, create_access_token, decode_token,
    store_otp, verify_otp, clear_otp, DEFAULT_USERS
)

# RAG System for Finance Knowledge
try:
    from rag_system import get_rag_system, query_knowledge
    RAG_AVAILABLE = True
    print("🤖 RAG system imported successfully")
except ImportError as e:
    RAG_AVAILABLE = False
    print(f"⚠️ RAG system not available: {e}")
except Exception as e:
    RAG_AVAILABLE = False
    print(f"⚠️ RAG system error: {e}")

# Optional Gemini AI support (using newer google-genai)
try:
    import google.genai as genai
    GENAI_AVAILABLE = True
except ImportError:
    # Fallback to old package for compatibility
    try:
        import google.generativeai as genai
        GENAI_AVAILABLE = True
    except ImportError:
        GENAI_AVAILABLE = False

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
if GENAI_AVAILABLE:
    if GEMINI_API_KEY:
        try:
            genai.configure(api_key=GEMINI_API_KEY)
            print("✅ Gemini AI configured successfully")
        except Exception as e:
            print(f"⚠️ Gemini configuration failed: {e}")
    else:
        print("⚠️ GEMINI_API_KEY is missing. Backend will use built-in knowledge base only.")
else:
    print("⚠️ google-generativeai is not installed. Backend will use built-in knowledge base only.")

# Initialize RAG if available
if RAG_AVAILABLE:
    print("🤖 Initializing CapitalAI RAG System...")
    rag_system = get_rag_system()
    print("✅ CapitalAI RAG System Ready")
else:
    print("⚠️ Running in fallback mode without RAG")
    rag_system = None

app = FastAPI(
    title="CapitalAI API",
    version="3.0.0",
    description="🤖 Advanced Financial AI Assistant with RAG (Retrieval Augmented Generation)",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:3001", "http://127.0.0.1:3001", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

billmart_kb = {
    "company": {
        "name": "BillMart Fintech Private Limited",
        "mission": "Empowering MSMEs with fast, transparent and affordable financial support.",
        "headquarters": "Mumbai , India",
        "founded": "2020",
        "overview": "BillMart Fintech Private Limited is a digital lending platform focused on MSME financing, invoice-backed credit, and supply chain support. We provide innovative financial solutions to help small and medium enterprises grow and thrive.",
        "vision": "To be the leading digital lending platform for MSMEs in India, making financial services accessible, affordable, and efficient.",
        "values": ["Transparency", "Innovation", "Customer-Centric", "Integrity", "Sustainability"],
        "team": "Our team consists of experienced fintech professionals, financial experts, and technology innovators with decades of combined experience in banking and technology.",
        "contact": {
            "email": "support@billmart.com",
            "phone": "+91-93-2694-6663",
            "address": "KP Aurum, 1102 , Marol Maroshi Rd, Sankasth Pada Welfare Society, Marol Naka, Andheri East, India"
        },
        "services": [
            "Invoice Financing",
            "Working Capital Loans",
            "Supply Chain Financing",
            "Digital Payments",
            "Business Credit Cards",
            "Merchant Cash Advance"
        ],
        "awards": ["Best Fintech Startup 2023", "Most Innovative Lending Platform 2024"],
        "partnerships": ["RBI Licensed NBFC", "Partnered with major banks and financial institutions"]
    },
    "products": {
        "invoice_financing": {
            "description": "Convert unpaid invoices into immediate cash flow with flexible repayment.",
            "features": ["Up to 90% of invoice value", "Flexible repayment terms", "No collateral required", "Quick approval"],
            "benefits": ["Improve cash flow", "Pay suppliers on time", "Grow your business faster"],
            "eligibility": "Businesses with active invoices, GST registered, minimum 6 months in operation",
            "interest_rate": "Starting from 12% p.a.",
            "processing_time": "24-48 hours"
        },
        "working_capital_loan": {
            "description": "Short-term credit for inventory, payroll, and operational expenses.",
            "features": ["Loan amount up to ₹50 lakhs", "Repayment period 6-18 months", "Flexible usage", "Quick disbursement"],
            "benefits": ["Manage working capital efficiently", "Seize business opportunities", "Smooth operations"],
            "eligibility": "GST registered MSMEs, minimum 1 year in business, good credit history",
            "interest_rate": "13-18% p.a.",
            "processing_time": "48-72 hours"
        },
        "supply_chain_financing": {
            "description": "Help your suppliers get paid faster while you manage cash flow more effectively.",
            "features": ["Dynamic discounting", "Reverse factoring", "Supplier financing", "Automated workflows"],
            "benefits": ["Strengthen supplier relationships", "Improve supply chain efficiency", "Better payment terms"],
            "eligibility": "Established businesses with active supply chains, good payment history",
            "interest_rate": "10-15% p.a.",
            "processing_time": "24-48 hours"
        },
        "digital_payments": {
            "description": "Seamless payment solutions for businesses and customers.",
            "features": ["UPI integration", "QR code payments", "Online payment gateway", "Mobile wallet"],
            "benefits": ["Faster transactions", "Reduced costs", "Enhanced customer experience"],
            "eligibility": "Any registered business",
            "pricing": "Transaction-based fees starting from 0.5%",
            "processing_time": "Instant"
        }
    },
    "faq": {
        "eligibility": {
            "question": "What are the eligibility criteria for BillMart loans?",
            "answer": "GST registered MSMEs with minimum 6 months in business, transparent financial records, and good credit history. Specific requirements vary by product."
        },
        "interest_rate": {
            "question": "What are the interest rates?",
            "answer": "Interest rates range from 10% to 18% per annum depending on the product, risk profile, and loan amount. Invoice financing starts at 12%, working capital loans at 13%."
        },
        "processing_time": {
            "question": "How long does it take to get approval?",
            "answer": "Most applications are reviewed within 24-48 hours. Digital applications can be approved in as little as 2 hours for pre-approved customers."
        },
        "documents": {
            "question": "What documents are required?",
            "answer": "GST registration certificate, bank statements (6-12 months), profit & loss statements, balance sheet, invoices, and KYC documents like PAN, Aadhaar."
        },
        "repayment": {
            "question": "What are the repayment options?",
            "answer": "Flexible repayment schedules including EMI, bullet payments, and invoice-linked repayments. Terms range from 3 to 24 months."
        },
        "credit_score": {
            "question": "Do you check credit score?",
            "answer": "We consider credit score as one factor but also evaluate business performance, cash flow, and industry trends for a holistic assessment."
        },
        "collateral": {
            "question": "Is collateral required?",
            "answer": "Most of our products are unsecured, especially invoice financing and working capital loans. Some products may require minimal collateral."
        },
        "online_application": {
            "question": "Can I apply online?",
            "answer": "Yes, our entire application process is online. You can apply through our website or mobile app with digital document upload."
        },
        "customer_support": {
            "question": "How can I contact customer support?",
            "answer": "You can reach us at support@billmart.com, call +91-80-1234-5678, or use our 24/7 chat support on the website."
        },
        "security": {
            "question": "Is my data secure?",
            "answer": "We use bank-grade encryption and comply with RBI guidelines. All data is stored securely and never shared without consent."
        }
    },
    "about": {
        "history": "Founded in 2020, BillMart started as a solution to the financing gap faced by MSMEs. We've helped over 10,000 businesses access funding worth ₹500 crores.",
        "impact": "Our platform has enabled MSMEs to grow 30% faster on average, create 50,000+ jobs, and contribute ₹2,000 crores to India's GDP.",
        "technology": "We use AI and machine learning for risk assessment, blockchain for secure transactions, and cloud infrastructure for scalability.",
        "csr": "We support financial literacy programs, women's entrepreneurship, and rural development initiatives."
    }
}

mock_db = {
    "BRW001": {
        "name": "Raj Kumar",
        "outstanding_amount": "₹50,000",
        "active_invoices": 3,
        "loan_limit": "₹5,00,000",
        "credit_score": 720,
        "company_name": "Raj Traders",
        "industry": "Retail",
    },
    "BRW002": {
        "name": "Priya Singh",
        "outstanding_amount": "₹1,25,000",
        "active_invoices": 5,
        "loan_limit": "₹8,00,000",
        "credit_score": 735,
        "company_name": "Priya Enterprises",
        "industry": "Manufacturing",
    },
}

user_accounts = {
    "+911234567890": {
        "name": "Raj Kumar",
        "borrower_id": "BRW001",
        "password": "raj123",
        "role": "borrower",
    },
    "+919876543210": {
        "name": "Priya Singh",
        "borrower_id": "BRW002",
        "password": "priya123",
        "role": "borrower",
    },
}

# Authentication storage - replaced with auth module
user_db = DEFAULT_USERS.copy()
otp_store: Dict[str, Dict] = {}
sessions: Dict[str, Dict] = {}

analytics_store = {
    "total_queries": 0,
    "by_role": {"borrower": 0, "internal": 0, "unknown": 0},
    "recent_queries": [],
}

class ChatRequest(BaseModel):
    message: str = Field(..., title="User question")
    conversation_history: Optional[List[Dict[str, str]]] = Field(default_factory=list)
    user_role: Optional[str] = Field(default="borrower")
    borrower_id: Optional[str] = None
    auth_token: Optional[str] = None
    language: Optional[str] = Field(default="hi")

class QueryRequest(BaseModel):
    borrower_id: str
    query_type: str

class SearchRequest(BaseModel):
    message: str

class AnalyticsResponse(BaseModel):
    total_queries: int
    borrower_queries: int
    internal_queries: int
    recent_queries: List[Dict[str, str]]

def normalize_role(role: Optional[str]) -> str:
    if not role:
        return "unknown"
    normalized = role.strip().lower()
    if normalized in ["borrower", "client", "customer"]:
        return "borrower"
    if normalized in ["internal", "employee", "staff"]:
        return "internal"
    return "unknown"

def normalize_language(language: Optional[str]) -> str:
    if not language:
        return "hi"
    normalized = language.strip().lower()
    if normalized in ["en", "english"]:
        return "en"
    return "hi"

def get_current_user(authorization: Optional[str] = Header(None)) -> TokenData:
    """Dependency to get current authenticated user"""
    if not authorization:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        token = authorization.replace("Bearer ", "")
        token_data = decode_token(token)
        if token_data is None:
            raise HTTPException(status_code=401, detail="Invalid or expired token")
        return token_data
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Authentication failed: {str(e)}")

def record_analytics(message: str, role: str) -> None:
    analytics_store["total_queries"] += 1
    analytics_store["by_role"].setdefault(role, 0)
    analytics_store["by_role"][role] += 1
    analytics_store["recent_queries"].insert(0, {
        "timestamp": datetime.now().isoformat(),
        "role": role,
        "message": message,
    })
    analytics_store["recent_queries"] = analytics_store["recent_queries"][:20]

def search_knowledge_base(query: str, language: str = "hi", user_info: Optional[Dict[str, str]] = None) -> str:
    query_lower = query.lower()

    if user_info and any(word in query_lower for word in ["outstanding", "balance", "बकाया", "राशि", "invoice", "चालान", "loan", "ऋण", "emi", "ईएमआई"]):
        borrower = mock_db.get(user_info["borrower_id"])
        if borrower:
            if language == "hi":
                return (
                    f"{borrower['name']} के लिए, आपकी वर्तमान बकाया राशि {borrower['outstanding_amount']} है। "
                    f"आपके पास {borrower['active_invoices']} सक्रिय चालान हैं।"
                )
            return (
                f"For {borrower['name']}, the current outstanding amount is {borrower['outstanding_amount']} "
                f"and there are {borrower['active_invoices']} active invoices."
            )

    answers = []

    if language == "hi":
        if any(word in query_lower for word in ["eligibility", "योग्यता", "योग्यता मानदंड"]):
            return "GST पंजीकृत MSMEs, कम से कम 6 महीने का व्यवसाय, पारदर्शी वित्तीय रिकॉर्ड, और अच्छा क्रेडिट इतिहास।"
        if any(word in query_lower for word in ["interest", "rate", "ब्याज", "दर"]):
            return "ब्याज दरें 10% से 18% प्रति वर्ष के बीच हैं, जो उत्पाद, जोखिम प्रोफ़ाइल और ऋण राशि पर निर्भर करती हैं।"
        if any(word in query_lower for word in ["documents", "दस्तावेज", "document", "कागजात"]):
            return "आवश्यक दस्तावेज़ों में GST पंजीकरण, बैंक स्टेटमेंट, लाभ-हानि विवरण, बैलेंस शीट, चालान, और PAN/Aadhaar KYC दस्तावेज़ शामिल हैं।"
        if any(word in query_lower for word in ["processing", "समय", "approval", "अनुमोदन"]):
            return "हम आमतौर पर 24-48 घंटे में निर्णय लेते हैं, और डिजिटल आवेदन जल्दी में 2 घंटे में अनुमोदित हो सकते हैं।"
        if any(word in query_lower for word in ["billmart", "billmart fintech", "company", "msme", "digital lending"]):
            return "BillMart Fintech Private Limited एक डिजिटल लेंडिंग प्लेटफ़ॉर्म है जो MSMEs को त्वरित, पारदर्शी और किफायती वित्तीय समाधान प्रदान करता है।"
    else:
        for key, value in billmart_kb["products"].items():
            if any(word in query_lower for word in key.split("_")) or any(word in query_lower for word in ["product", "loan", "finance", "invoice", "payment"]):
                answers.append(f"{key.replace('_', ' ').title()}: {value['description']}")
                break

        for key, value in billmart_kb["faq"].items():
            if any(word in query_lower for word in [key.replace('_', ' '), key, "eligibility", "interest", "documents", "processing"]):
                answers.append(f"{value['question']} {value['answer']}")

        if any(word in query_lower for word in ["billmart", "billmart fintech", "private limited", "company", "msme", "digital lending"]):
            company = billmart_kb["company"]
            answers.append(f"{company['name']}: {company['overview']}")
            answers.append(f"Mission: {company['mission']}")
            answers.append(f"Headquarters: {company['headquarters']}")

    if answers:
        return "\n".join(answers)

    if any(word in query_lower for word in ["hello", "hi", "नमस्ते", "hey", "greetings", "हैलो"]):
        return "नमस्ते! मैं BillMart Fintech Private Limited का AI सहायक हूँ। आप किस प्रकार की मदद चाहते हैं?" if language == "hi" else "Hello! I am the BillMart Fintech AI assistant. How can I assist you today?"

    return ""  # no direct match found

def translate_to_hindi(text: str) -> str:
    translations = {
        "eligibility": "योग्यता",
        "interest rate": "ब्याज दर",
        "documents": "दस्तावेज़",
        "processing time": "प्रसंस्करण समय",
        "invoice financing": "इनवॉइस फाइनेंसिंग",
        "working capital": "वर्किंग कैपिटल",
        "loan": "ऋण",
        "customer": "ग्राहक",
        "company": "कंपनी",
        "mission": "मिशन",
        "headquarters": "मुख्यालय",
        "support": "समर्थन",
    }
    for eng, hi in translations.items():
        text = re.sub(re.escape(eng), hi, text, flags=re.IGNORECASE)
    if not re.search(r"[\u0900-\u097F]", text):
        text = "BillMart AI सहायक: " + text
    return text

def build_response_text(message: str, role: str, borrower_id: Optional[str], history: List[Dict[str, str]], language: str = "hi") -> Dict[str, str]:
    lang = normalize_language(language)
    prompt_context = "\n".join([f"User: {item.get('user')}\nAssistant: {item.get('assistant')}" for item in history[-5:]])
    kb_text = search_knowledge_base(message, lang)
    follow_up_prompt = None

    if any(word in message.lower() for word in ["invoice", "bill", "चालान"]):
        follow_up_prompt = "क्या आप अपने चालान की राशि या भुगतान की समयसीमा जानना चाहते हैं?" if lang == "hi" else "Do you want to know the invoice amount or payment deadline?"
    elif any(word in message.lower() for word in ["loan", "ऋण", "कर्ज"]):
        follow_up_prompt = "क्या आप ईएमआई विकल्प या पुनर्भुगतान अवधि के बारे में पूछना चाहेंगे?" if lang == "hi" else "Would you like to know EMI options or repayment terms?"
    elif any(word in message.lower() for word in ["interest", "rate", "ब्याज", "दर"]):
        follow_up_prompt = "क्या आप भाग-बढ़त ब्याज या कुल लागत जानना चाहेंगे?" if lang == "hi" else "Would you like to understand the effective interest or total cost?"

    if GENAI_AVAILABLE and GEMINI_API_KEY:
        try:
            model = genai.GenerativeModel("gemini-1.5-flash")
            prompt = f"""
You are BillMart AI Assistant for BillMart Fintech Private Limited.
Role: {role}
Language: {'Hindi' if lang == 'hi' else 'English'}
Borrower ID: {borrower_id or 'N/A'}
Knowledge Base:\n{kb_text}\n
Conversation Context:\n{prompt_context}\n
User Question:\n{message}\n
Respond with a concise, professional answer in {'Hindi' if lang == 'hi' else 'English'}. If the question is from an internal user, include internal support guidance. Use only BillMart Fintech Private Limited information. Mention the company name when relevant.
"""
            try:
                result = model.generate_content(prompt)
                return {
                    "text": result.text.strip() if hasattr(result, "text") else str(result).strip(),
                    "follow_up": follow_up_prompt,
                }
            except AttributeError:
                result = model.generate(prompt)
                return {
                    "text": getattr(result, "text", str(result)).strip(),
                    "follow_up": follow_up_prompt,
                }
        except Exception:
            pass

    if kb_text:
        answer = kb_text
    else:
        answer = "I am BillMart AI Assistant. Please tell me a little more about your question so I can help you better." if lang == "en" else "मैं BillMart AI सहायक हूँ। कृपया अपने प्रश्न के बारे में थोड़ा और बताएं ताकि मैं आपको बेहतर मदद कर सकूँ।"

    if lang == "hi" and not re.search(r"[\u0900-\u097F]", answer):
        answer = translate_to_hindi(answer)

    if role == "internal":
        answer = f"[Internal] {answer}"
    elif role == "borrower":
        answer = f"[Borrower] {answer}"

    if borrower_id and borrower_id in mock_db:
        borrower = mock_db[borrower_id]
        user_summary = (
            f"For {borrower['name']}, the current outstanding amount is {borrower['outstanding_amount']} "
            f"and there are {borrower['active_invoices']} active invoices."
            if lang == "en"
            else f"{borrower['name']} के लिए, आपकी वर्तमान बकाया राशि {borrower['outstanding_amount']} है और सक्रिय चालान {borrower['active_invoices']} हैं।"
        )
        if user_summary not in answer:
            answer += f"\n\n{user_summary}"

    return {"text": answer, "follow_up": follow_up_prompt}

# Authentication Endpoints
@app.post("/auth/send-otp")
async def send_otp(request: SendOTPRequest):
    """Send OTP to user's phone number"""
    phone = request.phone.strip()
    
    if phone not in user_db:
        raise HTTPException(status_code=404, detail="Phone number not registered")
    
    otp = store_otp(phone, otp_store)
    
    return {
        "message": "OTP sent successfully",
        "otp": otp,  # For demo purposes; remove in production
        "expires_in": "5 minutes"
    }

@app.post("/auth/verify-otp")
async def verify_otp_endpoint(request: VerifyOTPRequest):
    """Verify OTP and create token"""
    phone = request.phone.strip()
    
    if phone not in user_db:
        raise HTTPException(status_code=404, detail="Phone number not registered")
    
    if not verify_otp(phone, request.otp, otp_store):
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")
    
    user = user_db[phone]
    access_token = create_access_token({
        "phone": phone,
        "borrower_id": user["borrower_id"],
        "role": user["role"]
    })
    
    clear_otp(phone, otp_store)
    
    return Token(
        access_token=access_token,
        token_type="bearer",
        user={
            "phone": phone,
            "name": user["name"],
            "borrower_id": user["borrower_id"],
            "role": user["role"]
        },
        message="Login successful"
    )

@app.post("/auth/login")
async def login(request: LoginRequest):
    """Login with phone number and password"""
    phone = request.phone.strip()
    
    if phone not in user_db:
        raise HTTPException(status_code=404, detail="Phone number not registered")
    
    user = user_db[phone]
    
    if not verify_password(request.password, user["password_hash"]):
        raise HTTPException(status_code=400, detail="Invalid password")
    
    access_token = create_access_token({
        "phone": phone,
        "borrower_id": user["borrower_id"],
        "role": user["role"]
    })
    
    return Token(
        access_token=access_token,
        token_type="bearer",
        user={
            "phone": phone,
            "name": user["name"],
            "borrower_id": user["borrower_id"],
            "role": user["role"]
        },
        message="Login successful"
    )

@app.get("/auth/profile")
async def get_profile(current_user: TokenData = Depends(get_current_user)):
    """Get authenticated user's profile"""
    phone = current_user.phone
    if phone not in user_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    user = user_db[phone]
    borrower_data = mock_db.get(user["borrower_id"], {})
    
    return {
        "phone": phone,
        "name": user["name"],
        "borrower_id": user["borrower_id"],
        "role": user["role"],
        "company_name": borrower_data.get("company_name"),
        "outstanding_amount": borrower_data.get("outstanding_amount"),
        "active_invoices": borrower_data.get("active_invoices"),
        "credit_score": borrower_data.get("credit_score"),
    }

@app.get("/")
async def root():
    return {"status": "BillMart API is running", "version": "2.0.0"}

@app.post("/chat")
async def chat(request: ChatRequest, current_user: TokenData = Depends(get_current_user)):
    role = normalize_role(request.user_role)
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    response_data = build_response_text(
        request.message,
        role,
        current_user.borrower_id,
        request.conversation_history or [],
        request.language or "hi",
    )
    record_analytics(request.message, role)

    return {
        "status": "success",
        "response": response_data["text"],
        "follow_up": response_data.get("follow_up"),
        "borrower_id": current_user.borrower_id,
        "user_name": user_db.get(current_user.phone, {}).get("name"),
        "role": role,
        "timestamp": datetime.now().isoformat(),
    }

@app.post("/query")
async def query_borrower(data: QueryRequest, current_user: TokenData = Depends(get_current_user)):
    # Users can only query their own data unless they are internal users
    if data.borrower_id != current_user.borrower_id and current_user.role != "internal":
        raise HTTPException(status_code=403, detail="Not authorized to access this data")
    
    borrower = mock_db.get(data.borrower_id)
    if not borrower:
        raise HTTPException(status_code=404, detail="Borrower not found")
    if data.query_type == "outstanding_amount":
        return {"response": f"{borrower['name']} का कुल बकाया राशि {borrower['outstanding_amount']} है."}
    if data.query_type == "active_invoices":
        return {"response": f"{borrower['name']} के पास {borrower['active_invoices']} सक्रिय चालान हैं."}
    raise HTTPException(status_code=400, detail="Unsupported query type")

@app.post("/search-kb")
async def search_kb(data: SearchRequest):
    results = search_knowledge_base(data.message)
    return {"status": "success", "query": data.message, "results": results, "timestamp": datetime.now().isoformat()}

@app.get("/products")
async def products():
    return {"status": "success", "products": billmart_kb["products"], "timestamp": datetime.now().isoformat()}

@app.get("/faq")
async def faq():
    return {"status": "success", "faq": billmart_kb["faq"], "timestamp": datetime.now().isoformat()}

@app.get("/analytics", response_model=AnalyticsResponse)
async def analytics():
    return {
        "total_queries": analytics_store["total_queries"],
        "borrower_queries": analytics_store["by_role"].get("borrower", 0),
        "internal_queries": analytics_store["by_role"].get("internal", 0),
        "recent_queries": analytics_store["recent_queries"],
    }

@app.post("/upload-invoice")
async def upload_invoice(file: UploadFile = File(...)):
    return {"status": "error", "message": "Invoice upload support is disabled in this build."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
