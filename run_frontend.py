"""
Script to run the Supply Chain Disruption Predictor frontend
"""

import subprocess
import sys
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_streamlit():
    """Run the Streamlit frontend"""
    logger = logging.getLogger(__name__)
    cmd = [
        sys.executable.replace('python', 'streamlit'),
        "run",
        "src/frontend.py",
        "--server.port=8501",
        "--server.headless=false",
        "--server.runOnSave=true"
    ]
    
    # If streamlit is not found in path, use it from the virtual environment
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "--version"], 
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        cmd[0] = sys.executable.replace('python', 'streamlit')
    except Exception as e:
        logger.warning(f"Streamlit not found in PATH: {e}, using virtual environment")
        # Use streamlit from the virtual environment
        cmd[0] = "venv/bin/streamlit"
    
    print("Starting Supply Chain Disruption Predictor frontend...")
    print("Frontend will be available at http://localhost:8501")
    print("Press Ctrl+C to stop the frontend")
    logger.info("Starting Streamlit frontend...")
    
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        logger.info("Frontend stopped by user")
        print("\nFrontend stopped.")
    except Exception as e:
        logger.error(f"Error running frontend: {e}")
        sys.exit(1)
if __name__ == "__main__":
    try:
        run_streamlit()
    except KeyboardInterrupt:
        print("\nFrontend terminated.")
        sys.exit(0)
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        sys.exit(1)