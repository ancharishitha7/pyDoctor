# 🩺 PyDoctor

## Python Project Health Checker

PyDoctor is a developer productivity tool that analyzes Python projects and provides a complete health report.

It checks project structure, dependencies, code quality, security practices, and gives recommendations to improve project reliability.

---

## 🚀 Features

### 🔍 Project Analysis

* Detects Python projects automatically
* Checks project structure
* Scans Python files recursively

### ✅ Health Checks

* Virtual environment detection
* requirements.txt validation
* Git repository detection
* `.env` file checking
* Test folder detection
* README documentation check

### 📊 Code Quality Analysis

* Python file count
* Total lines of code
* Largest Python file detection
* TODO/FIXME detection

### 🔐 Security Scanner

* `.gitignore` validation
* Basic secret detection
* Finds possible exposed:

  * API keys
  * Passwords
  * Tokens
  * Secrets

### 🧠 Recommendation Engine

Provides suggestions based on project health:

Example:

```
💡 Recommendations

→ Add pytest tests to improve reliability.
→ Resolve TODO comments before production.
→ Add documentation for better usability.
```

### 📄 Reports

* Rich terminal reports
* Automatic HTML report generation

Generated file:

```
pydoctor_report.html
```

---

# 📦 Installation

Clone the repository:

```bash
git clone <your-repository-url>
```

Navigate into the project:

```bash
cd pydoctor
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -e .
```

---

# 🖥️ Usage

## Full Project Scan

```bash
pydoctor scan .
```

Example output:

```
🩺 PyDoctor Scan

✔ Python project detected
✔ Virtual Environment Found
✔ requirements.txt Found

📊 Code Quality

Python Files: 18
Lines of Code: 881

🔐 Security

✔ .gitignore Found

💡 Recommendations

→ Resolve TODO/FIXME comments before production.
```

---

## Check Project Score

```bash
pydoctor score .
```

Example:

```
🩺 PyDoctor Score

Health Score: 95/100
Status: Excellent
```

---

## Generate HTML Report

```bash
pydoctor report .
```

Creates:

```
pydoctor_report.html
```

---

# 🏗️ Project Architecture

```
pydoctor/

├── pydoctor/
│
├── cli.py
│   └── Command router
│
├── commands/
│   ├── scan.py
│   ├── score.py
│   └── report.py
│
├── scanner.py
│   └── Project detection
│
├── checks.py
│   └── Health checks
│
├── quality.py
│   └── Code analysis
│
├── security.py
│   └── Security scanning
│
├── recommendations.py
│   └── Improvement suggestions
│
├── score.py
│   └── Health scoring
│
└── report.py
    └── Report generation
```

---

# 🧪 Testing

Run:

```bash
pytest
```

Current test coverage includes:

* Project scanner
* Security scanner
* Code quality analyzer
* Score engine

---

# 🎯 Future Improvements

* Advanced vulnerability scanning
* AI-powered code suggestions
* Dependency vulnerability reports
* GitHub Actions integration
* Interactive dashboard
* Plugin system

---

# 📜 License

MIT License

---

Built with Python ❤️
