from flask import Flask, request, jsonify
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

# Import the Flask app from backend
from app_simple import app

# Vercel serverless function handler
def handler(event, context):
    """
    Vercel serverless function handler
    Wraps the Flask app for Vercel deployment
    """
    return app
