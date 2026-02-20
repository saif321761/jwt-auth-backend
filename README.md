# 🔐 JWT Auth Backend

> A secure REST API built with **Django** and **Django REST Framework** featuring JWT-based authentication, user registration, and login system.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Django](https://img.shields.io/badge/Django-5.x-green?style=for-the-badge&logo=django)
![DRF](https://img.shields.io/badge/Django_REST_Framework-3.x-red?style=for-the-badge)
![JWT](https://img.shields.io/badge/JWT-SimpleJWT-orange?style=for-the-badge)

---

## 📋 Table of Contents

- [About The Project](#about-the-project)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [How JWT Works](#how-jwt-works)

---

## 📖 About The Project

This is the **backend API** for a JWT authentication system. It handles:

- ✅ User Registration
- ✅ User Login with JWT tokens
- ✅ Protected profile endpoint
- ✅ Token refresh system
- ✅ CORS configured for React frontend

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming Language |
| Django 5.x | Web Framework |
| Django REST Framework | API Building |
| SimpleJWT | JWT Token Management |
| django-cors-headers | Allow React frontend requests |
| SQLite | Database (default) |

---

## 📁 Project Structure

```
jwt-auth-backend/
├── jwt_auth/
│   ├── settings.py       ← Project settings, JWT config, CORS
│   ├── urls.py           ← Main URL routing
│   └── wsgi.py
├── users/
│   ├── serializers.py    ← Data validation for register
│   ├── views.py          ← Register & Profile API logic
│   └── urls.py           ← Auth URL patterns
├── manage.py
├── requirements.txt      ← All dependencies
└── .gitignore
```

---

## 🌐 API Endpoints

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| `POST` | `/api/auth/register/` | Create new user account | ❌ No |
| `POST` | `/api/auth/login/` | Login and get JWT tokens | ❌ No |
| `POST` | `/api/auth/token/refresh/` | Get new access token | ❌ No |
| `GET` | `/api/auth/profile/` | Get logged-in user profile | ✅ Yes |

---

### 📨 Request & Response Examples

**Register**
```json
POST /api/auth/register/
{
  "username": "john",
  "email": "john@example.com",
  "password": "Test@1234",
  "password2": "Test@1234"
}

Response 201:
{
  "user": { "id": 1, "username": "john", "email": "john@example.com" },
  "access": "eyJhbGci...",
  "refresh": "eyJhbGci..."
}
```

**Login**
```json
POST /api/auth/login/
{
  "username": "john",
  "password": "Test@1234"
}

Response 200:
{
  "access": "eyJhbGci...",
  "refresh": "eyJhbGci..."
}
```

**Profile** *(requires token)*
```json
GET /api/auth/profile/
Headers: Authorization: Bearer eyJhbGci...

Response 200:
{
  "id": 1,
  "username": "john",
  "email": "john@example.com"
}
```

---

## 🚀 Getting Started

Follow these steps to run the project locally.

### Prerequisites

Make sure you have installed:
- Python 3.10+
- pip

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/saif321761/jwt-auth-backend.git
cd jwt-auth-backend
```

**2. Create virtual environment**
```bash
python -m venv venv
```

**3. Activate virtual environment**
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**4. Install dependencies**
```bash
pip install -r requirements.txt
```

**5. Run migrations**
```bash
python manage.py migrate
```

**6. Start the server**
```bash
python manage.py runserver
```

Server runs at: `http://127.0.0.1:8000`

---

## ⚙️ Environment Variables

Currently the project uses Django's default `SECRET_KEY`. For production, create a `.env` file:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
```

> ⚠️ Never commit your `.env` file to GitHub. It is already in `.gitignore`.

---

## 🔑 How JWT Works

```
User Login
    ↓
Django verifies username + password
    ↓
Returns Access Token (60 min) + Refresh Token (7 days)
    ↓
Frontend stores tokens in localStorage
    ↓
Every API request sends: Authorization: Bearer <access_token>
    ↓
Access Token expires → use Refresh Token to get new one
    ↓
Refresh Token expires → user must login again
```

| Token | Lifetime | Purpose |
|---|---|---|
| Access Token | 60 minutes | Access protected APIs |
| Refresh Token | 7 days | Get new access token |

---

## 🔗 Related Repository

> Frontend repo (React + Vite):  
> 👉 [jwt-auth-frontend](https://github.com/saif321761/jwt-auth-frontend)

---

## 👨‍💻 Author

**Saif** — [@saif321761](https://github.com/saif321761)