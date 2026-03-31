import sys
import os

# Add the project root to sys.path to ensure correct imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ui.app import run_app

if __name__ == "__main__":
    run_app()
