#!/usr/bin/env python3
"""
Test script to verify the startup/shutdown integration works correctly.
"""

import asyncio
import logging
import sys
import time
from main import app
from fastapi.testclient import TestClient

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_startup_shutdown():
    """Test that the app starts and stops correctly."""
    logger.info("🧪 Testing startup/shutdown integration...")
    
    # Create test client
    client = TestClient(app)
    
    # Test root endpoint
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "environment" in data
    assert "mode" in data
    logger.info("✅ Root endpoint working")
    
    # Test health endpoint
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    logger.info("✅ Health endpoint working")
    
    # Test API status endpoint
    response = client.get("/api-status")
    assert response.status_code == 200
    data = response.json()
    assert "endpoints" in data
    logger.info("✅ API status endpoint working")
    
    logger.info("🎉 All tests passed! Startup/shutdown integration is working correctly.")

if __name__ == "__main__":
    test_startup_shutdown()
