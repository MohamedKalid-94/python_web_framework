
# Module 02 - Flask Environment Setup
# Interview Questions and Answers

## Beginner Questions

### 1. What is a virtual environment in Python?

A virtual environment is an isolated Python environment
that allows a project to maintain its own dependencies.

### 2. Why do we use virtual environments?

- Avoid dependency conflicts.
- Maintain project-specific packages.
- Isolate dependencies.
- Support reproducible development environments.

### 3. What is pip?

pip is Python's package installer.

It is used to install, upgrade and uninstall
Python packages.

### 4. How do you install Flask?

python -m pip install Flask

### 5. How do you check the Python version?

python --version

### 6. How do you check the pip version?

python -m pip --version

### 7. How do you create a virtual environment?

python -m venv venv

### 8. How do you activate a virtual environment?

Windows CMD:

venv\Scripts\activate

Windows PowerShell:

.\venv\Scripts\Activate.ps1

Linux / macOS:

source venv/bin/activate

### 9. How do you deactivate a virtual environment?

deactivate

### 10. What is requirements.txt?

It is a dependency file that lists Python packages
and their versions required by a project.

## Intermediate Questions

### 11. How do you generate requirements.txt?

python -m pip freeze > requirements.txt

### 12. How do you install dependencies from requirements.txt?

python -m pip install -r requirements.txt

### 13. What is the difference between pip and venv?

pip manages Python packages.

venv creates isolated Python environments.

### 14. Why should we activate the virtual environment
before installing Flask?

Activation ensures that package installation
uses the project's isolated Python environment,
when using the corresponding environment interpreter.

### 15. How do you verify Flask installation?

python -m flask --version

### 16. How do you check installed packages?

python -m pip list

### 17. How do you uninstall a Python package?

python -m pip uninstall package_name

### 18. What is an environment variable?

An environment variable is a configuration value
provided outside application source code.

### 19. How do you access environment variables in Python?

import os

value = os.getenv("VARIABLE_NAME")

### 20. Why should we not commit a virtual environment?

Virtual environments contain installed packages
and generated files that can be recreated.

They are platform-dependent and unnecessarily
increase repository size.

## Advanced Questions

### 21. What happens when two projects require
different versions of the same package?

Each project can use a separate virtual environment
with its own package version.

### 22. What is the difference between sys.prefix
and sys.base_prefix?

sys.prefix identifies the active Python environment.

sys.base_prefix identifies the base Python installation.

In a standard venv, they differ when the virtual
environment is active.

### 23. What is the purpose of .gitignore?

It prevents selected files and folders from being
tracked by Git.

Example:

.venv/
venv/
__pycache__/
.env

### 24. What is the difference between requirements.txt
and pyproject.toml?

requirements.txt commonly records dependencies
for pip installation.

pyproject.toml is a standardized project configuration
file that can define project metadata, dependencies,
build configuration and tool settings.

### 25. How do you ensure that the correct Python
interpreter is used in VS Code?

Select the interpreter from the project's virtual
environment using Python: Select Interpreter.

## Scenario-Based Questions

### 26. Flask is installed, but Python displays
"No module named flask". Why?

Possible reasons:

- Flask is installed in another environment.
- The wrong Python interpreter is selected.
- The virtual environment is not activated.

### 27. Why does one project work while another
project reports a package version conflict?

They may be using different dependency versions
or different Python environments.

### 28. How do you recreate a development environment
on another computer?

1. Install the required Python version.
2. Clone or copy the project.
3. Create a virtual environment.
4. Activate the environment.
5. Install requirements.txt.

### 29. How should sensitive configuration values
be managed?

Use environment variables or a secure secrets manager.
Avoid committing credentials to source control.

### 30. How do you troubleshoot a Flask installation?

1. Verify Python installation.
2. Check the active interpreter.
3. Verify virtual environment activation.
4. Check pip availability.
5. Install Flask using python -m pip.
6. Verify Flask using python -m flask --version.

## Interview Preparation Checklist

- [ ] Questions 1-10
- [ ] Questions 11-20
- [ ] Questions 21-25
- [ ] Questions 26-30
- [ ] Explain virtual environments.
- [ ] Demonstrate Flask installation.
- [ ] Explain dependency management.
- [ ] Troubleshoot a missing Flask package.
