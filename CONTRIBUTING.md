# Contributing to SignEase AI 🤝

Thank you for your interest in contributing to SignEase AI! We welcome contributions from the community to help make sign language communication more accessible worldwide.

## How to Contribute
1. **Fork the Repository** on GitHub.
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/<your-username>/sign-language-translator.git
   ```
3. **Create a branch** for your feature or bugfix:
   ```bash
   git checkout -b feature/new-gesture-support
   ```
4. **Implement changes & verify unit tests**:
   ```bash
   python -m unittest discover tests/
   ```
5. **Commit and Push**:
   ```bash
   git commit -m "feat: add support for ASL letter Z"
   git push origin feature/new-gesture-support
   ```
6. **Submit a Pull Request** describing your additions clearly.

## Code Standards
- Keep Python code PEP 8 compliant.
- Ensure all WebRTC streaming remains non-blocking (< 15ms compute per frame).
- Include unit test coverage for new kinematic angle solvers or classifiers.
