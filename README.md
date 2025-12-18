# Simple ML Project Bootstrap Toolkit

A simple, practical toolkit to **instantly create a clean Machine Learning project structure** with one command.

This repo provides **two options**:

1. **Python-based bootstrap script** (cross-platform, recommended)
2. **Bash-based bootstrap script** (fastest for Linux/macOS/Git Bash users)

Both options create the same ML-ready project structure.

---

##  What This Tool Creates

When you run either script, it creates a new project folder like this:

```
my_ml_project/
│
├── README.md          # Project overview
├── notes.md           # Experiments & observations
├── requirements.txt   # Python dependencies
├── .env               # Environment variables (ignored by git)
├── .env.example       # Safe template for env vars
├── .gitignore         # Git ignore rules (ML-ready)
└── ml_venv/            # Virtual environment (custom name)
```

This setup is suitable for:

* Machine Learning projects
* Data Science experiments
* MLOps & GenAI learning projects

---

##  Option 1: Python Bootstrap Script (Recommended)

###  File

```
project_bootstrap.py
```

###  Why use this?

* Works on **Windows, Linux, macOS**
* No shell dependency
* Easy to extend into a CLI later

---

###  How to Use (Without Alias – Testing Mode)

This is the **best way to test** the script initially.

####  Decide where projects should be created

Example:

```bash
cd ~/projects
```

####  Run the script using full path

**Linux / macOS / Git Bash**

```bash
python ~/dev-tools/project_bootstrap.py churn_prediction ml_venv
```

**Windows (PowerShell / CMD)**

```powershell
python C:\dev-tools\project_bootstrap.py churn_prediction ml_venv
```

Where:

* `churn_prediction` → Project folder name (no spaces)
* `ml_venv` → Virtual environment folder name

---

###  Expected Output

```
churn_prediction/
├── README.md
├── notes.md
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── ml_venv/
```

---

###  (Optional) Use with Alias for Faster Access

Once tested and working, you can create an alias.

**Linux / macOS / Git Bash**

```bash
alias mkprojpy="python ~/dev-tools/project_bootstrap.py"
```

Reload terminal:

```bash
source ~/.bashrc
```

Now you can run:

```bash
mkprojpy fraud_detection ml_env
```

---

##  Option 2: Bash Bootstrap Script (Fastest)

###  File

```
mkproj.sh
```

###  Why use this?

* Extremely fast
* One-line execution
* Ideal for Linux/macOS & Git Bash users

---

###  How to Use (Without Alias – Testing Mode)

####  Make the script executable (only once)

```bash
chmod +x mkproj.sh
```

If the script is stored elsewhere:

```bash
chmod +x ~/dev-tools/mkproj.sh
```

---

####  Go to the folder where projects should be created

```bash
cd ~/projects
```

---

####  Run the script

**If script is in current folder**

```bash
./mkproj.sh churn_prediction ml_venv
```

**If script is elsewhere**

```bash
~/dev-tools/mkproj.sh churn_prediction ml_venv
```

---

###  Expected Output

```
churn_prediction/
├── README.md
├── notes.md
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── ml_venv/
```

---

###  (Optional) Use with Alias

After testing:

```bash
alias mkproj="~/dev-tools/mkproj.sh"
```

Reload terminal:

```bash
source ~/.bashrc
```

Then run:

```bash
mkproj house_price_model hp_env
```

---

##  Best Practices (Highly Recommended)
* Secure environment variables
* Never commit `.env`
* Always commit `.env.example`

###  Dependencies

After installing packages:

```bash
pip freeze > requirements.txt
```

###  Virtual Environment

Activate it after creation:

**Linux / macOS**

```bash
source ml_venv/bin/activate
```

**Windows**

```powershell
ml_venv\Scripts\activate
```

---

##  Typical Workflow After Creation of project

```bash
venv_name\Scripts\activate  # Activate your virtual environment
git init
pip install -r requirements.txt
git add .
git commit -m "Initial DS/AI/ML or GenAI project setup"
```

---

##  Common Mistakes to Avoid These

 Passing script name as argument

```bash
mkprojpy project_bootstrap.py my_project my_env
```

 Running bash script with python

```bash
python mkproj.sh
```

 Forgetting `./` for bash scripts

```bash
mkproj.sh my_project my_env
```

---

##  Who Is This For?

* Data Scientists
* ML Engineers
* MLOps Engineers
* But Honestly, anyone who is tired of repetitive project setup like me..!

---

##  Future Improvements Ideas- what's next?

* Auto `git init`
* ML folder structure (`src/`, `notebooks/`, `data/`)
* Docker + Makefile (or setup.py) for better packaging of projects
* Convert into a pip-installable CLI

---

##  Final Note:

This tool is intentionally **simple, practical, and extensible**.

If you use it daily, you save **hours over a year** and build **real engineering discipline**.

Happy building ...!!!
