import React, { useState, useRef, useEffect } from "react";

const Chatbot = ({ userRole = "borrower", borrowerId = "BRW001", language = "hi", authToken = null }) => {
  const [messages, setMessages] = useState([
    {
      type: "bot",
      text:
        language === "en"
          ? "Hello! BillMart AI Assistant is here. How can I help you today?"
          : "नमस्ते! BillMart AI Assistant यहाँ है। आप क्या जानना चाहते हैं?",
    },
  ]);
  const [inputValue, setInputValue] = useState("");
  const [loading, setLoading] = useState(false);
  const [listening, setListening] = useState(false);
  const [voiceAvailable, setVoiceAvailable] = useState(false);
  const [followUpPrompt, setFollowUpPrompt] = useState("");
  const [analytics, setAnalytics] = useState(null);
  const [conversationHistory, setConversationHistory] = useState([]);
  const messagesEndRef = useRef(null);
  const recognitionRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  useEffect(() => {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
      setVoiceAvailable(false);
      return;
    }

    recognitionRef.current = new SpeechRecognition();
    recognitionRef.current.lang = language === "en" ? "en-US" : "hi-IN";
    recognitionRef.current.interimResults = false;
    recognitionRef.current.maxAlternatives = 1;
    recognitionRef.current.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      setInputValue(transcript);
      setListening(false);
    };
    recognitionRef.current.onerror = () => setListening(false);
    recognitionRef.current.onend = () => setListening(false);
    setVoiceAvailable(true);
  }, [language]);

  useEffect(() => {
    fetchAnalytics();
  }, []);

  const fetchAnalytics = async () => {
    try {
      const response = await fetch("http://localhost:8000/analytics");
      if (!response.ok) return;
      const data = await response.json();
      setAnalytics(data);
    } catch (error) {
      console.warn("Analytics fetch failed", error);
    }
  };

  const startVoice = () => {
    if (!voiceAvailable || !recognitionRef.current) return;
    if (listening) {
      recognitionRef.current.stop();
      setListening(false);
      return;
    }
    try {
      recognitionRef.current.start();
      setListening(true);
    } catch (error) {
      console.error(error);
      setListening(false);
    }
  };

  const appendMessage = (newMessage) => {
    setMessages((prev) => [...prev, newMessage]);
  };

  const sendMessage = async (e, overrideValue = null) => {
    if (e && e.preventDefault) e.preventDefault();
    const text = overrideValue !== null ? overrideValue : inputValue.trim();
    if (!text) return;

    appendMessage({ type: "user", text });
    setInputValue("");
    setLoading(true);
    setFollowUpPrompt("");

    try {
      const headers = {
        "Content-Type": "application/json",
      };
      
      // Add authorization header if token is available
      if (authToken) {
        headers["Authorization"] = `Bearer ${authToken}`;
      }
      
      const response = await fetch("http://localhost:8000/chat", {
        method: "POST",
        headers: headers,
        body: JSON.stringify({
          message: text,
          conversation_history: conversationHistory,
          user_role: userRole,
          borrower_id: borrowerId,
          language,
        }),
      });
      
      // Handle unauthorized response
      if (response.status === 401) {
        appendMessage({ type: "bot", text: "🔐 Session expired. Please login again." });
        localStorage.removeItem('auth_token');
        localStorage.removeItem('user_info');
        window.location.reload();
        return;
      }
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      const data = await response.json();
      const botText = data.response || "कुछ गलती हुई। कृपया दोबारा पूछें।";
      appendMessage({ type: "bot", text: botText });
      if (data.follow_up) setFollowUpPrompt(data.follow_up);
      setConversationHistory((prev) => [...prev, { user: text, assistant: botText }]);
      await fetchAnalytics();
    } catch (error) {
      console.error(error);
      appendMessage({ type: "bot", text: "❌ Backend से जुड़ने में विफल। सुनिश्चित करें कि backend http://localhost:8000 पर चल रहा है।" });
    } finally {
      setLoading(false);
    }
  };

  const handleQuickReply = (quickText) => {
    sendMessage(null, quickText);
  };

  const handleFollowUp = () => {
    if (!followUpPrompt) return;
    sendMessage(null, followUpPrompt);
    setFollowUpPrompt("");
  };

  const quickReplies = language === "en"
    ? [
        "Tell me about BillMart services",
        "What is eligibility?",
        "What are EMI options?",
        "Which documents are needed?",
        "How fast is approval?",
      ]
    : [
        "BillMart की सेवाएँ बताइए",
        "योग्यता क्या है?",
        "EMI विकल्प क्या हैं?",
        "कौन से दस्तावेज़ चाहिए?",
        "अनुमोदन कितनी जल्दी होता है?",
      ];

  const sendLabel = language === "en" ? "Send" : "भेजें";

  return (
    <div style={{ display: "flex", flexDirection: "column", height: "720px", border: "2px solid #667eea", borderRadius: "16px", overflow: "hidden", backgroundColor: "#fff", boxShadow: "0 8px 24px rgba(0,0,0,0.12)" }}>
      {/* Header */}
      <div style={{ background: "linear-gradient(135deg, #667eea 0%, #764ba2 100%)", color: "white", padding: "12px 18px", borderBottom: "2px solid #5b6ed0" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: "16px" }}>
          <div>
            <h2 style={{ margin: 0, fontSize: "1.2rem" }}>💬 BillMart Chat</h2>
            <div style={{ fontSize: "0.8rem", opacity: 0.9, marginTop: "4px" }}>
              {userRole} | {borrowerId} | {language === "en" ? "English" : "हिंदी"}
            </div>
          </div>
        </div>
      </div>

      {/* Compact Analytics Bar */}
      <div style={{ display: "flex", gap: "12px", padding: "10px 14px", backgroundColor: "#eef2ff", borderBottom: "1px solid #d6dbff", fontSize: "0.85rem", flexWrap: "wrap", alignItems: "center" }}>
        <div style={{ display: "flex", gap: "4px", alignItems: "center" }}>
          <span style={{ color: "#667eea", fontWeight: 700 }}>📊 {language === "en" ? "Total:" : "कुल:"}</span>
          <span style={{ color: "#0f172a", fontWeight: 600 }}>{analytics?.total_queries ?? 0}</span>
        </div>
        <div style={{ width: "1px", height: "18px", backgroundColor: "#cbd5e1" }}></div>
        <div style={{ display: "flex", gap: "4px", alignItems: "center" }}>
          <span style={{ color: "#667eea", fontWeight: 700 }}>👤 {language === "en" ? "Borrower:" : "उधारकर्ता:"}</span>
          <span style={{ color: "#0f172a", fontWeight: 600 }}>{analytics?.borrower_queries ?? 0}</span>
        </div>
        <div style={{ width: "1px", height: "18px", backgroundColor: "#cbd5e1" }}></div>
        <div style={{ display: "flex", gap: "4px", alignItems: "center" }}>
          <span style={{ color: "#667eea", fontWeight: 700 }}>🏢 {language === "en" ? "Internal:" : "आंतरिक:"}</span>
          <span style={{ color: "#0f172a", fontWeight: 600 }}>{analytics?.internal_queries ?? 0}</span>
        </div>
      </div>

      <div style={{ flex: 1, overflowY: "auto", padding: "14px", backgroundColor: "#f7f8ff", display: "flex", flexDirection: "column", gap: "10px" }}>
        {messages.map((msg, index) => (
          <div key={index} style={{ display: "flex", justifyContent: msg.type === "user" ? "flex-end" : "flex-start", animation: "fadeIn 0.3s ease-in" }}>
            <div style={{ maxWidth: "80%", padding: "10px 14px", borderRadius: "16px", background: msg.type === "user" ? "#667eea" : "#e9ecef", color: msg.type === "user" ? "white" : "#1f2937", fontSize: "0.9rem", lineHeight: 1.5, wordWrap: "break-word", boxShadow: "0 2px 6px rgba(0,0,0,0.08)" }}>
              {msg.text}
            </div>
          </div>
        ))}
        {loading && (
          <div style={{ display: "flex" }}>
            <div style={{ padding: "10px 14px", borderRadius: "16px", background: "#e9ecef", color: "#333", fontSize: "0.9rem" }}>⏳ {language === "en" ? "Thinking..." : "सोच रहा हूँ..."}</div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {followUpPrompt && (
        <div style={{ padding: "10px 14px", backgroundColor: "#eef2ff", borderTop: "1px solid #d6dbff", display: "flex", justifyContent: "space-between", alignItems: "center", gap: "10px", fontSize: "0.85rem" }}>
          <div style={{ color: "#2f3d91", fontWeight: 600, flex: 1 }}>{followUpPrompt}</div>
          <button onClick={handleFollowUp} style={{ border: "none", background: "#667eea", color: "white", padding: "8px 12px", borderRadius: "999px", cursor: "pointer", fontSize: "0.8rem", whiteSpace: "nowrap", fontWeight: 600 }}>
            Follow Up
          </button>
        </div>
      )}

      {/* Input Section */}
      <div style={{ padding: "10px 14px", backgroundColor: "#fff", borderTop: "1px solid #e2e8f0" }}>
        {/* Quick Replies */}
        <div style={{ display: "flex", flexWrap: "wrap", gap: "6px", marginBottom: "8px" }}>
          {quickReplies.map((text) => (
            <button 
              key={text} 
              onClick={() => handleQuickReply(text)} 
              style={{ 
                background: "#667eea", 
                color: "white", 
                border: "none", 
                borderRadius: "999px", 
                padding: "6px 12px", 
                cursor: "pointer", 
                fontSize: "0.75rem",
                fontWeight: 600,
                transition: "all 0.2s"
              }}
              onMouseOver={(e) => e.target.style.background = "#764ba2"}
              onMouseOut={(e) => e.target.style.background = "#667eea"}
            >
              {text.length > 20 ? text.substring(0, 17) + "..." : text}
            </button>
          ))}
        </div>

        {/* Input Form */}
        <form onSubmit={(e) => sendMessage(e)} style={{ display: "flex", gap: "8px", alignItems: "center" }}>
          <input
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            placeholder={language === "en" ? "Ask here..." : "यहाँ पूछें..."}
            style={{ flex: 1, minWidth: "180px", borderRadius: "999px", border: "1px solid #cbd5e1", padding: "10px 14px", fontSize: "0.9rem", outline: "none" }}
            disabled={loading}
          />
          <button 
            type="submit" 
            disabled={loading || !inputValue.trim()} 
            style={{ 
              padding: "10px 14px", 
              borderRadius: "999px", 
              border: "none", 
              background: "#667eea", 
              color: "white", 
              cursor: "pointer", 
              fontWeight: 700,
              fontSize: "0.85rem"
            }}
          >
            {loading ? "⏳" : sendLabel}
          </button>
          {voiceAvailable && (
            <button 
              type="button" 
              onClick={startVoice} 
              style={{ 
                padding: "10px 14px", 
                borderRadius: "999px", 
                border: "1px solid #667eea", 
                background: listening ? "#ff6b6b" : "white", 
                color: listening ? "white" : "#667eea", 
                cursor: "pointer", 
                fontWeight: 700,
                fontSize: "0.85rem"
              }}
            >
              {listening ? "⏹️" : "🎤"}
            </button>
          )}
        </form>
      </div>
    </div>
  );
};

export default Chatbot;