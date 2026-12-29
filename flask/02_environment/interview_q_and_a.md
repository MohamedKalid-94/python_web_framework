# Interview Q&A: Flask Environment

### 1. What is a virtual environment?
An isolated set of installed Python packages for one project.

### 2. Why is it needed?
It prevents version conflicts between projects.

### 3. What does `pip freeze` do?
It lists installed packages with their exact versions.

### 4. Why keep `requirements.txt`?
So others, CI and servers can install the same packages.

### 5. Why use environment variables?
Settings can change per machine without editing code, and secrets stay
out of Git.

### 6. `flask run` vs `python app.py`?
`flask run` uses the Flask command line and skips the
`if __name__ == "__main__"` block. `python app.py` runs that block.

### 7. What is the default port?
5000.