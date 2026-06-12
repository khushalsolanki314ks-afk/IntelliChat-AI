#!/usr/bin/env python
"""BillMart Backend Startup Script"""
import sys
import os
import subprocess

# Ensure we're in the backend directory
backend_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(backend_dir)

# Add current directory to path
sys.path.insert(0, backend_dir)

print("=" * 70)
print("🚀 Starting BillMart Chatbot Backend Server")
print("=" * 70)
print()

try:
    import uvicorn
    from api_server.main import app
    
    print("✅ All dependencies loaded successfully")
    print()
    print("📊 Backend Server Configuration:")
    print("   🌐 URL: http://127.0.0.1:8000")
    print("   📚 API Docs: http://127.0.0.1:8000/docs")
    print("   🔄 Auto-reload: Disabled (stable mode)")
    print()
    print("=" * 70)
    print()
    
    # Run the server
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info",
        access_log=True
    )
except Exception as e:
    print(f"❌ Error starting backend: {e}")
    sys.exit(1)
