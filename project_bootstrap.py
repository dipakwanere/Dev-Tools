import os
import sys
import subprocess
import re


def validate_name(name, label):
    if not re.match(r"^[a-zA-Z0-9_-]+$", name):
        print(f" Invalid {label}. Use letters, numbers, _ or - (no spaces).")
        sys.exit(1)


# Arguments check
if len(sys.argv) < 3:
    print("Usage: mkprojpy <project_name> <venv_name>")
    sys.exit(1)

project_name = sys.argv[1]
venv_name = sys.argv[2]

validate_name(project_name, "project name")
validate_name(venv_name, "venv name")

# Create project directory
os.makedirs(project_name, exist_ok=True)
os.chdir(project_name)

# Create virtual environment
subprocess.run([sys.executable, "-m", "venv", venv_name])

files = {
    "README.md": f"""# {project_name}

## Overview
Describe the ML problem and approach here.
""",
    "notes.md": """# Notes

- Ideas
- Experiments
- Results
""",
    "requirements.txt": """numpy
pandas
scikit-learn
matplotlib
seaborn
jupyter
python-dotenv
""",
    ".env": """# DO NOT COMMIT THIS FILE
# Example:
# OPENAI_API_KEY=
""",
    ".env.example": """# Copy this file to .env and fill values
OPENAI_API_KEY=
""",
    ".gitignore": f"""
# Virtual environments
{venv_name}/
.venv/

# Environment files
.env

# Python
__pycache__/
*.pyc

# Jupyter
.ipynb_checkpoints/

# Logs
*.log

# Data & Models
data/
datasets/
models/
*.csv
*.parquet
*.pkl
*.h5
*.onnx

# IDE
.vscode/
.idea/
""",
}

for file, content in files.items():
    with open(file, "w") as f:
        f.write(content.strip())

print(f"Project '{project_name}' created with venv '{venv_name}'")
