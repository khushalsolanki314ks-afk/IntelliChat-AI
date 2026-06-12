import React, { useState, useRef } from 'react';
import { Send, Mic, MicOff } from 'lucide-react'; // npm install lucide-react

const ChatInput = ({ onSendMessage }) => {
  const [input, setInput] = useState('');
  const [isRecording, setIsRecording] = useState(false);
  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);

  // 🎙️ Voice Recording Functions
  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      mediaRecorderRef.current = new MediaRecorder(stream);
      
      mediaRecorderRef.current.ondataavailable = (event) => {
        audioChunksRef.current.push(event.data);
      };

      mediaRecorderRef.current.onstop = () => {
        const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/wav' });
        audioChunksRef.current = [];
        
        // 🔄 Convert to text using Web Speech API
        const audioUrl = URL.createObjectURL(audioBlob);
        speechToText(audioUrl);
      };

      mediaRecorderRef.current.start();
      setIsRecording(true);
    } catch (err) {
      console.error('Mic access denied:', err);
      alert('Microphone access required!');
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current?.state === 'recording') {
      mediaRecorderRef.current.stop();
      setIsRecording(false);
    }
  };

  // 💬 Speech-to-Text (Browser Native)
  const speechToText = async (audioUrl) => {
    // Option 1: Web Speech API (Instant, Free)
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.lang = 'en-US';
    recognition.continuous = false;
    
    recognition.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      setInput(transcript);
      onSendMessage(transcript); // Auto-send!
    };
    
    recognition.onerror = () => {
      console.log('Speech recognition failed');
    };
    
    recognition.start();
  };

  // Send message (text or voice)
  const handleSend = () => {
    if (input.trim()) {
      onSendMessage(input);
      setInput('');
    }
  };

  // Enter key support
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="chat-input-container">
      <div className="input-wrapper">
        <textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Type message or press mic button..."
          className="message-input"
          rows={1}
        />
        
        {/* 🎙️ MIC BUTTON - RIGHT NEXT TO SEND */}
        <button
          onMouseDown={startRecording}
          onMouseUp={stopRecording}
          onTouchStart={startRecording}
          onTouchEnd={stopRecording}
          className={`mic-btn ${isRecording ? 'recording' : ''}`}
          title={isRecording ? "Stop Recording" : "Voice Input"}
        >
          {isRecording ? <MicOff size={20} /> : <Mic size={20} />}
        </button>

        {/* 📤 SEND BUTTON */}
        <button onClick={handleSend} className="send-btn" disabled={!input.trim()}>
          <Send size={20} />
        </button>
      </div>
    </div>
  );
};

export default ChatInput;