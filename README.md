# 🔐 FortiPass

### Privacy-First Password Strength & Security Analyzer

FortiPass is a cybersecurity-focused web application that analyzes password strength using multiple security indicators such as password length, character composition, entropy, predictable patterns, security warnings, and improvement recommendations.

The project is being developed as a cybersecurity learning and portfolio project, with a focus on secure coding, privacy, API development, password security, and practical cybersecurity concepts.

---

## ✨ Features

### Current Features

- 🔐 Password strength analysis
- 📊 Password score from 0–100
- 🧮 Password entropy calculation
- 🔠 Uppercase/lowercase detection
- 🔢 Number detection
- 🔣 Special-character detection
- 🔁 Repeated-character detection
- 🔢 Common sequence detection
- ⚠️ Security warnings
- 💡 Password improvement recommendations
- 🌐 REST API using FastAPI
- ⚛️ React + TypeScript frontend
- 📱 Responsive dark-themed interface
- 🧪 Unit tests for password-analysis logic

### Planned Features

- [ ] Advanced password-strength estimation using zxcvbn
- [ ] Crack-time estimation
- [ ] Privacy-preserving leaked-password checking
- [ ] Secure password generator
- [ ] Detailed password security reports
- [ ] Improved pattern detection
- [ ] Docker support
- [ ] GitHub Actions CI/CD
- [ ] Production deployment

---

## 🏗️ Architecture

<pre>
                         ┌─────────────────────┐
                         │        User         │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │   React Frontend    │
                         │  TypeScript + Vite  │
                         └──────────┬──────────┘
                                    │
                              HTTP / JSON
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │   FastAPI Backend   │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │ Password Analyzer   │
                         │                     │
                         │ • Strength          │
                         │ • Entropy           │
                         │ • Pattern checks    │
                         │ • Recommendations   │
                         └─────────────────────┘
</pre>

---

## 🛠️ Tech Stack

### Frontend

- React
- TypeScript
- Vite
- CSS

### Backend

- Python
- FastAPI
- Pydantic
- Uvicorn

### Security

- Password entropy analysis
- Password pattern detection
- Character-set analysis
- Secure input handling
- Planned zxcvbn integration
- Planned k-anonymity-based password leak detection

### Testing

- Pytest

---

## 📂 Project Structure

<pre>
FortiPass/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   │       └── password.py
│   │   │
│   │   ├── schemas/
│   │   │   └── password.py
│   │   │
│   │   ├── services/
│   │   │   ├── entropy.py
│   │   │   └── strength.py
│   │   │
│   │   ├── tests/
│   │   │   ├── test_entropy.py
│   │   │   └── test_strength.py
│   │   │
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── styles/
│   │   │   └── App.css
│   │   ├── App.tsx
│   │   ├── index.css
│   │   └── main.tsx
│   │
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── tsconfig.json
│   └── vite.config.ts
│
├── docs/
│   ├── api.md
│   └── architecture.md
│
├── .gitignore
├── LICENSE
├── README.md
└── SECURITY.md
</pre>

---

# 🚀 Getting Started

## Prerequisites

Make sure you have installed:

- Python 3.12+
- Node.js 20+
- npm
- Git

Python 3.12 is recommended for better compatibility with the cybersecurity libraries used by the project.

---

## ⚙️ Backend Setup

Open a terminal inside the `backend` folder.

### 1. Create a virtual environment

**Windows**

`python -m venv venv`

Activate it:

`.\venv\Scripts\activate`

**macOS / Linux**

`python3 -m venv venv`

`source venv/bin/activate`

### 2. Install dependencies

`python -m pip install -r requirements.txt`

### 3. Start the API

`python -m uvicorn app.main:app --reload`

The backend will run at:

**http://127.0.0.1:8000**

### API Documentation

FastAPI automatically provides interactive API documentation at:

**http://127.0.0.1:8000/docs**

---

## ⚛️ Frontend Setup

Open a **second terminal** inside the `frontend` folder.

### 1. Install dependencies

`npm install`

### 2. Start the development server

`npm run dev`

The frontend will normally run at:

**http://localhost:5173**

Keep both the backend and frontend terminals running while developing.

---

# 🔌 API Example

## Analyze Password

### Endpoint

`POST /password/analyze`

### Request

<pre>
{
  "password": "ExamplePassword123!"
}
</pre>

### Example Response

<pre>
{
  "password_length": 19,
  "entropy": 124.0,
  "score": 100,
  "strength": "Very Strong",
  "has_uppercase": true,
  "has_lowercase": true,
  "has_numbers": true,
  "has_symbols": true,
  "warnings": [],
  "suggestions": []
}
</pre>

> The exact score and entropy depend on the password and the current analysis implementation.

---

# 🧪 Running Tests

From the `backend` directory:

`pytest`

For detailed output:

`pytest -v`

The test suite currently covers the core entropy and password-strength functionality.

---

# 🔒 Security & Privacy

FortiPass follows a **privacy-first approach**.

### Current Design

- Passwords are processed in memory.
- Plaintext passwords are not intentionally stored.
- No password database is required for basic analysis.
- Generated files and environments are excluded through `.gitignore`.

### Important Security Practices

- Never use real passwords during development.
- Never commit passwords, API keys, tokens, or secrets.
- Never log plaintext passwords.
- Do not store passwords in browser local storage.
- Restrict CORS before production deployment.
- Review the complete security architecture before deploying publicly.

See `SECURITY.md` for additional security considerations.

---

# 🧠 Password Entropy

The initial entropy engine uses the concept:

**Entropy = Length × log₂(Character Set Size)**

A password containing lowercase letters, uppercase letters, numbers, and symbols has a larger theoretical search space than one containing only lowercase characters.

However:

> **Theoretical entropy does not always represent real-world password strength.**

For example:

`Password123!`

contains multiple character types but is still predictable because attackers can use dictionaries, common-password lists, and pattern-based guessing.

Future versions of FortiPass will combine entropy with advanced password-strength estimation and pattern analysis.

---

# 🎯 Learning Objectives

This project is designed to develop practical skills in:

- Python
- React
- TypeScript
- FastAPI
- REST API development
- Secure coding
- Password security
- Entropy
- Input validation
- API security
- Unit testing
- Git & GitHub
- Cybersecurity engineering

---

# 🗺️ Roadmap

### Completed

- [x] Project structure
- [x] Entropy calculator
- [x] Basic password-strength engine
- [x] FastAPI backend
- [x] React frontend
- [x] Frontend ↔ backend integration
- [x] Unit tests

### Planned

- [ ] Advanced password-strength analysis
- [ ] zxcvbn integration
- [ ] Crack-time estimation
- [ ] Secure password generator
- [ ] Password leak detection
- [ ] k-anonymity implementation
- [ ] Security report generation
- [ ] Improved UI/UX
- [ ] Docker
- [ ] GitHub Actions
- [ ] Deployment

---

# 🤝 Contributing

This is primarily a cybersecurity learning project, but suggestions and improvements are welcome.

To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Add or update tests.
5. Commit your changes.
6. Open a pull request.

Example:

`git checkout -b feature/password-generator`

---

# ⚠️ Disclaimer

FortiPass is intended for:

- Cybersecurity education
- Secure software development learning
- Password-security research
- Authorized security testing

It is **not intended** for credential theft, unauthorized access, password attacks, or misuse of leaked credentials.

Only analyze passwords and systems that you own or have explicit permission to test.

---

# 👨‍💻 Author

**Sambhav Adhikari**

Computer Science Engineering Student  
Cybersecurity & AI Security Enthusiast

---

## ⭐ Support

If you find FortiPass useful, consider giving the repository a ⭐ on GitHub.

More cybersecurity features will be added as the project develops.
