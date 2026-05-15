# 🤝 Contributing to CodeArena

Thank you for your interest in contributing to CodeArena! This guide will help you get started.

## 📋 How to Contribute

### Reporting Bugs
1. Check if the bug has already been reported in [Issues](https://github.com/gitstq/CodeArena/issues)
2. If not, create a new issue with:
   - Clear description of the bug
   - Steps to reproduce
   - Expected vs actual behavior
   - Your environment (OS, Python version, browser)

### Suggesting Features
1. Open an issue with the `[Feature Request]` label
2. Describe the feature and its use case
3. Explain why it would benefit the project

### Submitting Code
1. Fork the repository
2. Create a feature branch: `git checkout -b feat/your-feature-name`
3. Make your changes
4. Write tests if applicable
5. Commit with conventional commits: `git commit -m "feat: add your feature"`
6. Push to your fork: `git push origin feat/your-feature-name`
7. Open a Pull Request

## 📝 Commit Convention

We use [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `style:` Code style changes (formatting, semicolons)
- `refactor:` Code refactoring
- `test:` Adding or updating tests
- `chore:` Maintenance tasks

## 🏗️ Adding Challenges

To add a new built-in challenge:

1. Add your challenge to `server/challenges_data.py`
2. Follow the existing format with all required fields
3. Include test cases, hints, and starter code for all 4 languages
4. Test your challenge locally before submitting

## 📜 Code Style

- Python: Follow PEP 8
- JavaScript: Use consistent formatting
- Add docstrings to all functions
- Use type hints in Python code

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.
