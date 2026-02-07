import sys
import os

print(f"CWD: {os.getcwd()}")
print(f"Path: {sys.path}")

try:
    import server
    print("SUCCESS: server imported")
except ImportError as e:
    print(f"FAILURE: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    print(f"FAILURE: {e}")
    import traceback
    traceback.print_exc()
