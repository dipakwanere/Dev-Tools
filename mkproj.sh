#!/bin/bash

PROJECT_NAME=$1
VENV_NAME=$2

if [[ -z "$PROJECT_NAME" || -z "$VENV_NAME" ]]; then
  echo "Usage: mkproj <project_name> <venv_name>"
  exit 1
fi

if [[ "$PROJECT_NAME" =~ [[:space:]] || "$VENV_NAME" =~ [[:space:]] ]]; then
  echo " Invalid. names must not contain spaces"
  exit 1
fi

mkdir "$PROJECT_NAME" && cd "$PROJECT_NAME" || exit
python -m venv "$VENV_NAME"

touch README.md notes.md requirements.txt .env .env.example .gitignore

cat <<EOT > requirements.txt
numpy
pandas
scikit-learn
matplotlib
seaborn
jupyter
python-dotenv
EOT

cat <<EOT > .env.example
OPENAI_API_KEY=
EOT

cat <<EOT > .gitignore
$VENV_NAME/
.venv/
.env
__pycache__/
*.pyc
.ipynb_checkpoints/
data/
datasets/
models/
*.csv
*.parquet
*.pkl
*.h5
.vscode/
.idea/
EOT

echo "Project '$PROJECT_NAME' created with venv '$VENV_NAME'"
