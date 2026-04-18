# Python Project Template (VS Code • Pytest • GitLens • Google Docstrings)

A clean, minimal, and fully reproducible Python project template designed for use with VS Code. Includes pytest, Google‑style docstrings, GitLens‑optimized structure, and a workspace file for instant setup.

## 📁 Project Structure

```plaintext
📁 wordcount/
├── 📁 src/                          # Source code (importable modules)
│   └── 📁 wordcount                 # Package directory 
│       ├── 📄 wordcount.py          # Module file 
│       └── 📄 __init__.py           # Makes directory a package
├── 📁 tests/                        # Pytest test suite
│   └── 📄 test_wordcount.py         # Unit tests
├── 📁 .vscode/                      # Editor settings (pytest, GitLens, docstrings)
│   └── 📄 settings.json
├── 📄 pyproject.toml                # Project metadata + pytest config
├── 📄 .gitignore                    # Files not tracked by GitHub
├── 📄 wordcount.code-workspace      
└── 📄 README.md                     # This File

```



## 🧪 Running Tests

### VS Code
- Open the Testing panel (beaker icon)
- Click Run All Tests

### Terminal
pytest

Pytest is configured through `pyproject.toml`:

[tool.pytest.ini_options]
pythonpath = ["src"]

This ensures imports like `from src.example.example import add` work without extra path hacks.


## 🔧 Common Tasks

### Add a New Module to Your Package
```bash
# Create a new .py file in your package
touch src/your_package/my_module.py

# Create a test file for it
touch tests/test_my_module.py
```

### Add a New Dependency
```bash
# Install the package
pip install package_name

# Add it to pyproject.toml
# Edit the [project] dependencies section

# Reinstall with your changes
pip install .[dev]
```

### Run Tests with Coverage
```bash
# Install coverage (add to [project.optional-dependencies] first)
pip install coverage pytest-cov

# Run tests with coverage
pytest --cov=src --cov-report=html
```

## 🐛 Troubleshooting

### Imports like `from src.example.example import ...` fail
**Solution**: Ensure your pytest configuration in `pyproject.toml` has:
```toml
[tool.pytest.ini_options]
pythonpath = ["src"]
```

And run pytest from the project root directory.

### `.venv` folder is large / slowing down Git
**Solution**: Ensure `.venv/` is in your `.gitignore`:
```bash
# In .gitignore
.venv/
venv/
env/
```

### Virtual environment not activating on Windows
**Solution**: If the activation script fails, try:
```powershell
# Allow script execution (one-time)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate
.venv\Scripts\Activate.ps1
```

### Changes to pyproject.toml not taking effect
**Solution**: Reinstall the package in editable mode:
```bash
pip install -e .[dev]
```

## 📚 Additional Resources

- [Python Packaging Guide](https://packaging.python.org/)
- [pytest Documentation](https://docs.pytest.org/)
- [PEP 517 - Python packaging build backend specification](https://www.python.org/dev/peps/pep-0517/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [VS Code Python Extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python)

## 📦 Dependencies

This template intentionally keeps dependencies minimal:

- Python (any modern version)
- pytest (installed via pip)
- VS Code extensions:
  - Python
  - Pylance
  - GitLens
  - Jupyter
  - autoDocstring

## 🎯 Purpose

This template is ideal for:
- Small utilities
- Prototypes
- Teaching and onboarding
- GitHub template repositories
- Reproducible workflows
- Clean GitLens‑visible commit history

## 📜 License

You may use, modify, or extend this template freely.