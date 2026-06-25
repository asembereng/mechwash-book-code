# Make sure your virtual environment is active
pip install django>=5.1

# django-admin startproject creates the project scaffold
# Note: we name it "config" not the default "myproject"
django-admin startproject config .   # the dot puts files in current directory

# Verify the directory structure
ls
# config/   manage.py
