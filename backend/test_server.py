#!/usr/bin/env python
"""Test script to verify the server is working correctly."""

import sys
import subprocess
import time
import requests

def check_dependencies():
    """Check if all required packages are installed."""
    packages = {
        'fastapi': 'fastapi',
        'uvicorn': 'uvicorn',
        'pydantic': 'pydantic',
        'python-dotenv': 'dotenv',
        'google-generativeai': 'google.generativeai'
    }
    missing = []
    
    for display_name, import_name in packages.items():
        try:
            __import__(import_name)
            print(f"✅ {display_name} is installed")
        except ImportError:
            print(f"❌ {display_name} is NOT installed")
            missing.append(display_name)
    
    return missing

def test_server():
    """Test if the server is running correctly."""
    try:
        response = requests.get('http://127.0.0.1:8000/', timeout=5)
        if response.status_code == 200:
            print("✅ Server is responding correctly!")
            print(f"   Response: {response.json()}")
            return True
    except requests.exceptions.ConnectionError:
        print("❌ Server is not responding. Make sure it's running on port 8000")
        return False
    except Exception as e:
        print(f"❌ Error testing server: {e}")
        return False

def test_query():
    """Test the /query endpoint."""
    try:
        payload = {
            "borrower_id": "borrower123",
            "message": "What is BillMart?",
            "user_role": "borrower"
        }
        response = requests.post('http://127.0.0.1:8000/query', json=payload, timeout=10)
        if response.status_code == 200:
            print("✅ /query endpoint is working!")
            data = response.json()
            print(f"   Response: {data.get('response', 'No response')[:100]}...")
            return True
    except Exception as e:
        print(f"❌ Error testing /query endpoint: {e}")
        return False

def main():
    """Main test function."""
    print("\n" + "="*60)
    print("BillMart Chatbot Backend Test Suite")
    print("="*60 + "\n")
    
    # Check dependencies
    print("📦 Checking Dependencies...\n")
    missing = check_dependencies()
    
    if missing:
        print(f"\n⚠️ Missing packages: {', '.join(missing)}")
        print("Install them with: pip install " + " ".join(missing))
        return False
    
    print("\n✅ All dependencies are installed!\n")
    
    # Test server
    print("🔍 Testing Server Connection...\n")
    if not test_server():
        print("\n⚠️ Server is not running. Start it with:")
        print("   python -m uvicorn api_server.main:app --host 0.0.0.0 --port 8000 --reload")
        return False
    
    print("\n" + "-"*60)
    print("🧪 Testing API Endpoints...\n")
    
    # Test query endpoint
    test_query()
    
    print("\n" + "="*60)
    print("✅ All tests completed!")
    print("="*60 + "\n")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
