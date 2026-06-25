# Create the virtual environment inside your project folder
python -m venv .venv

# Activate it (macOS/Linux)
source .venv/bin/activate

# Activate it (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Your prompt changes to show (.venv)
# Now pip install goes into .venv, not system Python
