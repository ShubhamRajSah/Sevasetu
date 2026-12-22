"""
Vercel Serverless Entrypoint for SevaSetu FastAPI Backend.
Automatically routes /api/* requests to the FastAPI app defined in backend/main.py.
"""
import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.main import app  # noqa: E402, F401
