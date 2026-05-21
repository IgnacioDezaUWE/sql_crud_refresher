import sys
import os
import subprocess
import platform

if sys.version_info < (3, 10):
    print("Error: Python 3.10 or higher is required.")
    sys.exit(1)

VENV_DIR = ".venv"
NOTEBOOK = "sql_crud_refresher.ipynb"
BIN      = "Scripts" if platform.system() == "Windows" else "bin"

subprocess.run([sys.executable, "-m", "venv", VENV_DIR], check=True)
subprocess.run([os.path.join(VENV_DIR, BIN, "pip"), "install", "-r", "requirements.txt"], check=True)
subprocess.run([os.path.join(VENV_DIR, BIN, "jupyter"), "notebook", NOTEBOOK])
