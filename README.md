# Mini-VulnFinBot

## Project Description
Financial assistant REST API with a secure CI/CD pipeline.

## Technologies
Python 3.12, Flask, Pytest, GitHub Actions, Docker,
Bandit, Semgrep, pip-audit, Trivy, OWASP ZAP.

## Project Structure
- app/ - Flask application
- tests/ - Automated tests
- security/ - Security rules
- reports/ - Security reports
- .github/workflows/ - CI/CD pipeline
- Dockerfile - Container configuration

## Installation
pip install -r requirements.txt

## Run Application
python run.py

## API Endpoints
- GET /health
- POST /api/chat

## Run Tests
python -m pytest -v

## CI/CD Pipeline
Automated testing, static analysis, dependency scanning,
container scanning and dynamic security testing.

## Security Reports
Available in GitHub Actions under Artifacts.

## Security Improvements
- HTTP security headers
- Improved Content Security Policy
- Updated Docker packages
- Fixed insecure eval() usage in a test branch
- Input validation

## AI Security
All five mock AI security tests passed.
Real LLM security requires additional testing.

## Conclusion
The project demonstrates automated security testing
and vulnerability remediation using CI/CD.
