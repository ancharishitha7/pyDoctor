# PyDoctor — Python Project Health Checker

PyDoctor is a command-line developer utility that inspects a Python project and reports basic project-health signals. It checks for common project setup elements, summarises source-code size, reviews Git ignore configuration, calculates a weighted health score, and can generate an HTML report.

## Features

- **Project detection:** checks for common Python project indicators.
- **Setup checks:** looks for a virtual environment and dependency manifest.
- **Project scoring:** evaluates virtual environment, dependencies, Git repository, environment file, tests, and README presence.
- **Code overview:** reports the number of Python files and lines of code, excluding common generated and environment folders.
- **Security hygiene check:** checks whether a `.gitignore` file exists.
- **Recommendations:** displays suggestions based on the checks.
- **HTML report:** generates a report containing the project name, score, and check details.

## Tech stack

- Python
- Rich for terminal output
- Hatchling for package builds

## Requirements

- Python 3.8 or newer (as declared in `pyproject.toml`).
- pip.

## Install locally

Clone the repository:

```bash
git clone https://github.com/ancharishitha7/pyDoctor.git
cd pyDoctor
```

Create and activate a virtual environment.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project in editable mode:

```bash
python -m pip install --upgrade pip
python -m pip install -e .
```

## CLI usage

Run the commands from the installed environment:

```bash
pydoctor scan .
pydoctor score .
pydoctor report .
```

You can also pass a path to another Python project:

```bash
pydoctor scan ../sample-project
pydoctor score ../sample-project
pydoctor report ../sample-project
```

### Commands

| Command | Purpose |
| --- | --- |
| `pydoctor scan <path>` | Runs project detection, the full weighted checklist, code overview, security hygiene check, and recommendations. |
| `pydoctor score <path>` | Calculates a weighted score from the configured project checks. |
| `pydoctor report <path>` | Calculates the score and generates an HTML report. |

If no command is supplied, the CLI prints usage instructions.

## How the score works

The score is calculated from these weighted checks:

- Virtual environment — 15 points
- Dependency manifest — 15 points
- Git repository — 15 points
- Environment file — 10 points
- Tests — 15 points
- README documentation — 10 points

The weights total 80 possible points. PyDoctor converts the earned weighted points into a percentage from 0 to 100, so results are comparable even if the configured total weight changes. Treat the result as a project-setup indicator, not a formal security certification or a measure of code correctness.

## Project layout

- `pydoctor/cli.py` — command-line entry point.
- `pydoctor/scanner.py` — Python project detection and path helpers.
- `pydoctor/commands/` — scan, score, and report command handlers.
- Other modules provide checks, scoring, code-quality summaries, security hygiene checks, recommendations, and report generation.

## Current limitations

- The scan is a lightweight project-health assessment; it does not prove that code is secure or bug-free.
- The current security hygiene check includes checking for a `.gitignore`; this is not a vulnerability scan.
- The score is based on the presence of selected project practices and should not be interpreted as a universal quality rating.
- Review the generated report and recommendations before using them in a production workflow.

## Author

**Rishitha Ancha**

- GitHub: https://github.com/ancharishitha7
- LinkedIn: https://www.linkedin.com/in/rishitha-ancha-083431315/
