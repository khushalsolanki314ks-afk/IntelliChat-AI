#!/usr/bin/env python
import sys
sys.path.insert(0, '.')

try:
    print("Attempting to import api_server.main...")
    from api_server.main import app
    print("✅ Successfully imported app from api_server.main")
    print(f"App: {app}")
except Exception as e:
    print(f"❌ Error importing: {e}")
    import traceback
    traceback.print_exc()
