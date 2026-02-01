# FastAPI Auth Starter

A minimal FastAPI authentication starter template with JWT tokens and user management.

## Features

- User registration and login
- JWT token authentication
- Password hashing with bcrypt
- SQLAlchemy database integration
- Protected routes with user dependency injection

## API Endpoints

### Authentication
- `POST /auth/sign-up` - Register new user
- `POST /auth/sign-in` - Login user
- `GET /auth/user` - Get current user (protected)

## Quick Start

1. Clone and install dependencies:
```bash
uv add fastapi uvicorn sqlalchemy passlib python-jose bcrypt python-multipart
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database URL and JWT secret
```

3. Run the server:
```bash
uvicorn main:app --reload
```

## Usage

### Register User
```bash
curl -X POST "http://localhost:8000/auth/sign-up" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass"}'
```

### Login
```bash
curl -X POST "http://localhost:8000/auth/sign-in" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass"}'
```

### Access Protected Route
```bash
curl -X GET "http://localhost:8000/auth/user" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## Project Structure

- `routers/auth.py` - Authentication endpoints
- `core/models.py` - Database models
- `core/types.py` - Pydantic schemas
- `core/database.py` - Database configuration
- `utils.py` - JWT utilities

Perfect starter for FastAPI projects requiring authentication!