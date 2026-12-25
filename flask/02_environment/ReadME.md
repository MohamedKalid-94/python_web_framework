
# Module 02 - Flask Environment Setup

## Objective
Set up a Python development environment for Flask application development.

## Learning Objectives
- Understand Python environment prerequisites.
- Verify Python and pip installations.
- Understand virtual environments.
- Create and activate virtual environments.
- Install Flask.
- Verify Flask installation.
- Understand requirements.txt.
- Understand environment variables.
- Manage project dependencies.

## Topics Covered
1. Python Environment Prerequisites
2. Python Version Verification
3. Understanding pip
4. Understanding Virtual Environments
5. Creating a Virtual Environment
6. Activating and Deactivating Environments
7. Installing Flask
8. Verifying Flask Installation
9. requirements.txt
10. Environment Variables
11. Dependency Management
12. Common Installation Errors

## Development Environment
- Python 3.11 or later
- pip
- Visual Studio Code
- Terminal / Command Prompt
- Flask

## Installation Commands

### Create Virtual Environment
python -m venv venv

### Activate - Windows CMD
venv\Scripts\activate

### Activate - Windows PowerShell
.\venv\Scripts\Activate.ps1

### Activate - Linux / macOS
source venv/bin/activate

### Install Flask
python -m pip install Flask

### Verify Flask
python -m flask --version

### Save Dependencies
python -m pip freeze > requirements.txt

### Install Dependencies
python -m pip install -r requirements.txt

### Deactivate Environment
deactivate

## Completion Checklist
- [ ] Verify Python installation.
- [ ] Verify pip installation.
- [ ] Understand virtual environments.
- [ ] Create virtual environment.
- [ ] Activate virtual environment.
- [ ] Install Flask.
- [ ] Verify Flask installation.
- [ ] Generate requirements.txt.
- [ ] Understand environment variables.
- [ ] Complete exercises.
- [ ] Prepare interview questions.

## Expected Outcome
Successfully configure an isolated Python environment
and install Flask for application development.
