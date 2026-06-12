#!/usr/bin/env python
"""Simple startup script for BillMart backend server"""
import sys
import os

# Add current directory to path so api_server can be imported
sys.path.insert(0, os.path.dirname(__file__))

# Now import and run uvicorn
if __name__ == "__main__":
    import uvicorn
    from api_server.main import app
    
    print("Starting BillMart Backend Server...")
    print("=" * 60)
    print("🚀 Server will be available at: http://127.0.0.1:8000")
    print("📚 API Documentation: http://127.0.0.1:8000/docs")
    print("=" * 60)
    
    uvicorn.run(app, host="127.0.0.1", port=8000)
