# Install the project and all dependencies
pip install -e ".[dev]"    # -e = editable mode; [dev] = include dev extras

# Add a new dependency
pip install some-package
# Then add it to pyproject.toml manually — pip install alone doesn't update pyproject.toml!
