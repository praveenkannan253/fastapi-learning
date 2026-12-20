# Secure AI Chatbot – Backend

A secure, multi-user backend built with **Python and FastAPI**, designed as the foundation for an AI-powered chatbot application.

This project implements user authentication, JWT-based authorization, password hashing, conversation management, database integration, and automated API testing.

## Features

- User registration and login
- Secure password hashing using Argon2
- JWT-based authentication
- Protected API endpoints
- User-specific conversation management
- Conversation creation, retrieval, and deletion
- Input validation using Pydantic
- Pagination for conversation listing
- SQLAlchemy database integration
- Database migrations using Alembic
- Automated tests using Pytest

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| SQLAlchemy | ORM and database operations |
| Pydantic | Data validation and serialization |
| PostgreSQL | Relational database |
| SQLite | Testing database |
| Alembic | Database migrations |
| PyJWT | JWT authentication |
| pwdlib / Argon2 | Password hashing |
| Pytest | Automated testing |
| uv | Dependency and environment management |

## Project Structure

```text
FastAPI Authentication/
│
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── dependencies.py
│   │   └── security.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   └── conversation.py
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   ├── users.py
│   │   ├── conversations.py
│   │   └── healthy.py
│   │
│   ├── schemas/
│   │   ├── user.py
│   │   ├── token.py
│   │   └── conversation.py
│   │
│   └── main.py
│
├── alembic/
│   └── versions/
│
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   ├── test_authorization.py
│   ├── test_conversation_pagination.py
│   ├── test_conversation_validation.py
│   ├── test_database.py
│   └── test_security.py
│
├── main.py
├── alembic.ini
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd <YOUR_PROJECT_DIRECTORY>
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root.

Configure the variables required by your application:

- `DATABASE_URL`
- `SECRET_KEY`
- `ALGORITHM`
- `ACCESS_TOKEN_EXPIRE_MINUTES`
- `APP_NAME`
- `DEBUG`

Use the variable names and formats defined in `app/core/config.py`.

Never commit your actual `.env` file or secret keys.

### 4. Run database migrations

```bash
uv run alembic upgrade head
```

### 5. Start the development server

```bash
uv run uvicorn app.main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Running Tests

Execute the complete test suite:

```bash
uv run python -m pytest -v
```

The project currently has **24 passing automated tests** covering:

- API functionality
- Authentication and security
- Authorization and resource ownership
- Conversation validation
- Pagination
- Database operations

## API Overview

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Authenticate a user |
| GET | `/users/me` | Retrieve current user |
| POST | `/conversations/` | Create a conversation |
| GET | `/conversations/` | List user conversations |
| GET | `/conversations/{conversation_id}` | Retrieve a conversation |
| DELETE | `/conversations/{conversation_id}` | Delete a conversation |

*Refer to the Swagger documentation at `/docs` for the exact request and response schemas.*

## Security

- Passwords are stored as Argon2 hashes.
- JWT tokens are used for authenticated access.
- Protected endpoints require valid authentication.
- Conversation queries enforce user ownership.
- Input validation helps reject invalid requests.
- Secrets are configured through environment variables.

## Project Goal

This project is part of my journey towards becoming an **AI Engineer**.

The objective is to establish strong Python backend engineering fundamentals before extending the application with AI/ML, LLM integration, Retrieval-Augmented Generation (RAG), and agentic AI capabilities.

---

**Status:** Core FastAPI authentication and conversation backend implemented.  
**Testing:** 24 automated tests passing.