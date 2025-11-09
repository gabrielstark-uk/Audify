#!/usr/bin/env python3
"""
Simple Audify Backend Runner
This script starts a minimal backend server for Audify
"""

from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route('/')
def index():
    """Root route"""
    return jsonify({
        "application": "Audify AI",
        "status": "running",
        "message": "Backend server is operational",
        "frontend": "http://localhost:3000",
        "api_docs": "/api/health"
    })

@app.route('/api/health')
def health():
    """Health check"""
    return jsonify({
        "status": "ok",
        "message": "Audify AI API is running"
    })

@app.route('/api/formats')
def formats():
    """Get supported formats"""
    return jsonify({
        "formats": ["wav", "mp3", "flac", "ogg"]
    })

if __name__ == '__main__':
    print("=" * 50)
    print("  Audify Backend Server")
    print("=" * 50)
    print(f"  Starting on: http://localhost:5000")
    print(f"  API Health: http://localhost:5000/api/health")
    print("=" * 50)
    print()
    
    app.run(host='0.0.0.0', port=5000, debug=True)
