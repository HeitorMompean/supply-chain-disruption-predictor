#!/usr/bin/env python3
"""
Script to run the Supply Chain Disruption Predictor API
"""

import uvicorn
import sys
import logging
from src.api import app

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

if __name__ == "__main__":
    logger = logging.getLogger(__name__)
    try:
        print("Starting Supply Chain Disruption Predictor API server...")
        print("Server will be available at http://localhost:8000")
        print("Press Ctrl+C to stop the server")
        logger.info("Starting API server...")
        
        uvicorn.run(
            "src.api:app",
            host="0.0.0.0",
            port=8000,
            reload=False,
            log_level="info"
        )
    except KeyboardInterrupt:
        logger.info("API server stopped by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"API server error: {e}")
        sys.exit(1)