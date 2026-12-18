# Run the data preprocessing and screening pipeline for the Meridian CreditSense project

from pathlib import Path
import subprocess
import sys

# Ensure the repository root is correctly identified 
try:
    repo_root = Path(__file__).resolve().parents[1]
    subprocess.run([sys.executable, repo_root / "src" / "vehicle_preprocessing.py"], check=True)
    subprocess.run([sys.executable, repo_root / "src" / "casualty_preprocessing.py"], check=True)
    subprocess.run([sys.executable, repo_root / "src" / "collision_preprocessing.py"], check=True)
except subprocess.CalledProcessError as e:
    print(f"An error occurred while running the pipeline: {e}")
    raise
else:
    print("Pipeline ran successfully.")
