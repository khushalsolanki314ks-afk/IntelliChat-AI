# Contributing to CapitalAI

Thank you for your interest in contributing! We're excited to have you join our community. This document provides guidelines and instructions for contributing.

## 🎯 How to Contribute

### 1. Reporting Bugs
If you find a bug, please report it by creating an issue with:
- **Clear title** describing the bug
- **Step-by-step reproduction** instructions
- **Expected behavior** vs actual behavior
- **Environment** (OS, Python version, etc.)
- **Screenshots** if applicable

### 2. Suggesting Features
We love new ideas! Please submit feature requests with:
- **Clear description** of the feature
- **Use case** and benefits
- **Potential implementation approach** (optional)
- **Related issues** or discussions

### 3. Submitting Code

#### Setup Development Environment
```bash
# Clone repository
git clone https://github.com/yourusername/CapitalAI.git
cd CapitalAI

# Create virtual environment
python -m venv env
source env/Scripts/activate  # Windows: env\Scripts\activate

# Install development dependencies
pip install -r requirements-dev.txt
pip install -r backend/requirements.txt

# Install frontend dependencies
cd frontend && npm install && cd ..
```

#### Code Standards
- **Python**: Follow [PEP 8](https://pep8.org/)
- **JavaScript**: Follow [Airbnb Style Guide](https://github.com/airbnb/javascript)
- **Docstrings**: Use Google-style docstrings
- **Type hints**: Use Python type hints for clarity

#### Before Submitting PR
```bash
# Run tests
pytest tests/ -v

# Code quality checks
flake8 backend/ --max-line-length=100
black backend/ --check
isort backend/ --check-only

# Auto-format code
black backend/
isort backend/

# Run linting
pylint backend/api_server/
eslint frontend/src/
```

#### Pull Request Process

1. **Fork the repository** and create a feature branch
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** with clear, atomic commits
   ```bash
   git commit -m "Add new RAG feature for document analysis"
   ```

3. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

4. **Create a Pull Request** with:
   - **Clear title** and description
   - **Link to related issues** (Closes #123)
   - **Screenshots/demos** for UI changes
   - **Testing instructions** for reviewers
   - **Checklist**:
     - [ ] Tests pass locally
     - [ ] Code follows style guide
     - [ ] Documentation updated
     - [ ] No breaking changes
     - [ ] Commit messages are clear

### 4. Improving Documentation
Documentation improvements are greatly appreciated:
- **README updates** - clarity, examples, setup
- **API documentation** - endpoint descriptions, examples
- **Architecture docs** - system design, data flow
- **Tutorials** - step-by-step guides
- **Troubleshooting** - common issues and solutions

## 📋 Areas Needing Help

### High Priority
- [ ] Comprehensive test suite (backend)
- [ ] Frontend component testing
- [ ] Documentation expansion
- [ ] Performance optimizations
- [ ] Docker containerization

### Medium Priority
- [ ] GitHub Actions CI/CD pipeline
- [ ] Additional financial knowledge base content
- [ ] Internationalization (more languages)
- [ ] Mobile app improvements
- [ ] Analytics dashboard

### Community Requests
- [ ] Real-time market data integration
- [ ] Advanced portfolio analysis
- [ ] Custom AI model fine-tuning
- [ ] Browser extension
- [ ] CLI tool

## 🔍 Code Review Process

### For Reviewers
- Be constructive and supportive
- Ask clarifying questions
- Suggest improvements, don't demand
- Review within 48 hours if possible
- Use GitHub suggestions for minor fixes

### For Contributors
- Respond to feedback promptly
- Explain your reasoning when needed
- Push updates without force-pushing (preserve review context)
- Feel free to ask for clarification

## 📦 Dependencies

### Adding New Packages
Before adding a new dependency:
1. Check if functionality exists in current stack
2. Ensure it's actively maintained
3. Check for security vulnerabilities
4. Keep requirements.txt organized

Update with:
```bash
pip install package-name
pip freeze > requirements.txt
```

## 🧪 Testing

### Writing Tests
```python
# Example test structure
import pytest
from api_server.rag_system import query_knowledge

def test_rag_query_financial_literacy():
    """Test RAG system with financial literacy question"""
    result = query_knowledge("What is compound interest?")
    assert result["answer"] is not None
    assert len(result["source_documents"]) > 0

@pytest.mark.asyncio
async def test_api_endpoint():
    """Test API endpoint with async"""
    response = await client.get("/api/health")
    assert response.status_code == 200
```

### Running Tests
```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_rag.py -v

# Run with coverage
pytest --cov=backend tests/

# Watch mode (requires pytest-watch)
ptw
```

## 🚀 Release Process

1. **Version bump** (semantic versioning)
   - Major: Breaking changes
   - Minor: New features
   - Patch: Bug fixes

2. **Update CHANGELOG.md**
3. **Create release notes**
4. **Tag release**: `git tag v3.0.0`
5. **Push tag**: `git push --tags`

## 📚 Resources

- [GitHub Docs](https://docs.github.com)
- [Python Best Practices](https://docs.python-guide.org)
- [React Documentation](https://react.dev)
- [FastAPI Tutorial](https://fastapi.tiangolo.com)
- [LangChain Documentation](https://python.langchain.com)

## 💬 Discussion Channels

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: Q&A and brainstorming
- **Discord** (optional): Real-time chat
- **Email**: maintainers@capitalai.dev

## 🎓 Learning Resources

For contributors new to the technologies:
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/learn/)
- [React Hooks](https://react.dev/reference/react)
- [Vector Databases](https://www.pinecone.io/learn/vector-database/)
- [Retrieval Augmented Generation](https://python.langchain.com/docs/use_cases/question_answering/)

## ⚖️ License

By contributing to CapitalAI, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors will be:
- Listed in [CONTRIBUTORS.md](./CONTRIBUTORS.md)
- Thanked in release notes
- Mentioned in README achievements
- Given appropriate credit for significant work

---

<div align="center">

**Thank you for contributing to CapitalAI! 🚀**

Questions? Open an issue or join our discussions!

</div>
