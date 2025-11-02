# DEPRECATED: This file has been replaced by the new modular structure.
# Please use 'python run.py' or 'uvicorn app.main:app --reload' to start the application.
# The new structure is located in the 'app' directory.

print("WARNING: This main.py file is deprecated.")
print("Please use the new structure:")
print("  python run.py")
print("  or")
print("  uvicorn app.main:app --reload")

# Legacy import for backward compatibility
from app.main import app