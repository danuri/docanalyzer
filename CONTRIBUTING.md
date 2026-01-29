# Contributing to Document Analyzer

Terima kasih atas minat Anda untuk berkontribusi pada Document Analyzer! 🎉

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Commit Guidelines](#commit-guidelines)
- [Pull Request Process](#pull-request-process)

---

## 📜 Code of Conduct

Proyek ini mengikuti prinsip:
- **Respect**: Hormati semua kontributor
- **Collaboration**: Bekerja sama dengan baik
- **Quality**: Prioritaskan kualitas code
- **Documentation**: Dokumentasikan perubahan Anda

---

## 🤝 How Can I Contribute?

### Reporting Bugs

Jika menemukan bug, buat issue dengan informasi:
- **Deskripsi bug**: Apa yang terjadi?
- **Steps to reproduce**: Bagaimana cara reproduce?
- **Expected behavior**: Apa yang seharusnya terjadi?
- **Screenshots**: Jika applicable
- **Environment**: OS, Python version, Docker version

### Suggesting Enhancements

Untuk feature request:
- **Use case**: Kenapa feature ini diperlukan?
- **Proposed solution**: Bagaimana implementasinya?
- **Alternatives**: Alternatif lain yang sudah dipertimbangkan?

### Code Contributions

1. **Bug fixes**: Selalu welcome!
2. **New features**: Diskusikan dulu via issue
3. **Documentation**: Perbaikan dokumentasi sangat dihargai
4. **Tests**: Tambahkan tests untuk code baru

---

## 🛠️ Development Setup

### Prerequisites
- Python 3.11+
- Git
- Docker (optional, untuk testing)

### Setup Local Environment

```bash
# 1. Fork repository
# 2. Clone your fork
git clone https://github.com/YOUR_USERNAME/docanalyzer.git
cd docanalyzer

# 3. Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# 4. Install dependencies
pip install -r requirements.txt

# 5. Install development dependencies
pip install pytest pytest-cov black flake8 mypy

# 6. Create feature branch
git checkout -b feature/your-feature-name
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test
pytest app/tests/test_validation.py
```

### Running Locally

```bash
# Development mode (auto-reload)
uvicorn app.main:app --reload

# Access API
open http://localhost:8000/docs
```

---

## 📝 Coding Standards

### Python Style Guide

Ikuti [PEP 8](https://pep8.org/) dengan beberapa penyesuaian:

```python
# Good
def validate_document(entities: dict, rule: dict) -> dict:
    """
    Validate document based on rules.
    
    Args:
        entities: Extracted entities from document
        rule: Validation rules
        
    Returns:
        Validation result with score and issues
    """
    score = 0
    issues = []
    # ... implementation
    return {"score": score, "issues": issues}

# Bad
def validate(e,r):
    s=0
    i=[]
    return {"score":s,"issues":i}
```

### Code Formatting

```bash
# Format code with Black
black app/

# Check with flake8
flake8 app/

# Type checking with mypy
mypy app/
```

### Naming Conventions

- **Files**: `snake_case.py`
- **Classes**: `PascalCase`
- **Functions**: `snake_case()`
- **Variables**: `snake_case`
- **Constants**: `UPPER_CASE`

### Documentation

```python
# Function docstring
def extract_entities(text: str) -> dict:
    """
    Extract entities from text using regex patterns.
    
    Args:
        text: Input text from OCR
        
    Returns:
        Dictionary of extracted entities
        
    Example:
        >>> extract_entities("Nama: John Doe")
        {"NAMA": "John Doe"}
    """
    pass

# Class docstring
class EntityExtractor:
    """
    Entity extractor using regex pattern matching.
    
    Attributes:
        patterns: Dictionary of regex patterns
        
    Methods:
        extract: Extract entities from text
    """
    pass
```

---

## 📝 Commit Guidelines

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting)
- **refactor**: Code refactoring
- **test**: Adding tests
- **chore**: Maintenance tasks

### Examples

```bash
# Good commits
git commit -m "feat(api): add batch validation endpoint"
git commit -m "fix(ocr): handle empty PDF pages"
git commit -m "docs(readme): update installation guide"
git commit -m "test(validator): add tests for entity extraction"

# Bad commits
git commit -m "update"
git commit -m "fix bug"
git commit -m "changes"
```

### Detailed Commit

```bash
git commit -m "feat(signature): add PSrE BSSN certificate validation

- Add support for BSSN trusted root certificates
- Implement certificate chain validation
- Add tests for signature verification

Closes #123"
```

---

## 🔄 Pull Request Process

### Before Submitting

1. **Update from main**
   ```bash
   git checkout main
   git pull upstream main
   git checkout your-feature-branch
   git rebase main
   ```

2. **Run tests**
   ```bash
   pytest --cov=app
   ```

3. **Format code**
   ```bash
   black app/
   flake8 app/
   ```

4. **Update documentation**
   - Update README.md if needed
   - Add docstrings
   - Update CHANGES_SUMMARY.md

### Submitting PR

1. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create Pull Request** on GitHub

3. **Fill PR template**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation update
   - [ ] Refactoring
   
   ## Testing
   - [ ] Tests added/updated
   - [ ] All tests passing
   - [ ] Manual testing done
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Documentation updated
   - [ ] No breaking changes
   - [ ] Commits are clean
   
   ## Related Issues
   Closes #123
   ```

### PR Review Process

1. **Automated checks**: CI/CD must pass
2. **Code review**: At least 1 approval required
3. **Testing**: Reviewer will test changes
4. **Merge**: Squash and merge to main

---

## 🧪 Testing Guidelines

### Writing Tests

```python
# app/tests/test_entity_extractor.py
import pytest
from app.services.entity_extractor import EntityExtractor

def test_extract_nama():
    """Test extracting NAMA entity"""
    extractor = EntityExtractor()
    text = "Nama: John Doe"
    entities = extractor.extract(text)
    
    assert "NAMA" in entities
    assert entities["NAMA"] == "John Doe"

def test_extract_empty_text():
    """Test handling empty text"""
    extractor = EntityExtractor()
    entities = extractor.extract("")
    
    assert entities == {}

@pytest.mark.parametrize("text,expected", [
    ("NIP: 123456", "123456"),
    ("NIP : 123456", "123456"),
    ("NIP:123456", "123456"),
])
def test_extract_nip_variations(text, expected):
    """Test NIP extraction with variations"""
    extractor = EntityExtractor()
    entities = extractor.extract(text)
    
    assert entities.get("NIP") == expected
```

### Test Coverage

Aim for:
- **Unit tests**: 80%+ coverage
- **Integration tests**: Critical paths
- **Edge cases**: Error handling

---

## 📚 Documentation Guidelines

### Code Comments

```python
# Good: Explain WHY, not WHAT
# Use fuzzy matching to handle typos in institution names
similarity = fuzzy_match(extracted, whitelist)

# Bad: Obvious comment
# Calculate similarity
similarity = fuzzy_match(extracted, whitelist)
```

### README Updates

When adding features:
1. Update feature list
2. Add usage examples
3. Update API documentation
4. Add to roadmap if applicable

---

## 🎯 Priority Areas

Contributions especially welcome in:

1. **Testing**: More test coverage
2. **Documentation**: Improve docs
3. **Performance**: Optimization
4. **Features**: From roadmap
5. **Bug fixes**: Open issues

---

## 💡 Tips for Contributors

### Good First Issues

Look for issues labeled:
- `good first issue`
- `help wanted`
- `documentation`

### Getting Help

- **Questions**: Open a discussion
- **Stuck**: Comment on your PR
- **Ideas**: Open an issue first

### Recognition

Contributors will be:
- Listed in README
- Mentioned in release notes
- Appreciated! 🙏

---

## 📞 Contact

- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Email**: [your-email@example.com]

---

Thank you for contributing! 🚀

**Happy Coding!** ❤️
