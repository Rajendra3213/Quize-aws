# AWS Exam Prep Platform - Backend

A scalable and production-ready FastAPI backend for the AWS exam preparation platform.

## Architecture

The backend follows a clean architecture pattern with clear separation of concerns:

```
app/
├── core/           # Core configuration and utilities
│   ├── config.py   # Environment configuration
│   ├── database.py # Database connection
│   └── security.py # Authentication utilities
├── models/         # SQLAlchemy models
├── schemas/        # Pydantic schemas for validation
├── services/       # Business logic layer
├── api/           # API routes and endpoints
│   └── endpoints/ # Individual endpoint modules
└── utils/         # Utility functions
```

## Features

- **Modular Architecture**: Clean separation of concerns
- **Environment Configuration**: Configurable via environment variables
- **Input Validation**: Pydantic schemas for request/response validation
- **Security**: Password hashing and JWT token support
- **Error Handling**: Proper HTTP status codes and error messages
- **Database**: SQLAlchemy ORM with relationship management
- **API Documentation**: Auto-generated OpenAPI/Swagger docs
- **Docker Support**: Containerized deployment
- **CORS**: Configurable cross-origin resource sharing

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Run the application:**
   ```bash
   python run.py
   ```

4. **Access the API:**
   - API: http://localhost:8000
   - Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

## API Endpoints

### Core Endpoints
- `GET /` - Welcome message
- `GET /health` - Health check
- `GET /api/v1/openapi.json` - OpenAPI specification

### User Management
- `POST /api/v1/users/` - Create user

### Channel Management
- `POST /api/v1/channels/` - Create channel

### Questions
- `GET /api/v1/questions/` - Get all questions
- `GET /api/v1/questions/random/{count}` - Get random questions

### Quiz
- `POST /api/v1/quiz/join-channel/` - Join quiz channel
- `POST /api/v1/quiz/submit-answer/` - Submit answer
- `POST /api/v1/quiz/submit/` - Submit quiz

### Admin
- `POST /api/v1/admin/login` - Admin login
- `POST /api/v1/admin/questions` - Add question
- `PUT /api/v1/admin/questions/{id}` - Update question
- `DELETE /api/v1/admin/questions/{id}` - Delete question

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PROJECT_NAME` | Application name | "AWS Exam Prep Platform" |
| `DATABASE_URL` | Database connection string | "sqlite:///./quiz.db" |
| `SECRET_KEY` | JWT secret key | "your-secret-key" |
| `BACKEND_CORS_ORIGINS` | Allowed CORS origins | ["http://localhost:3000"] |
| `DEFAULT_ADMIN_USERNAME` | Default admin username | "admin" |
| `DEFAULT_ADMIN_PASSWORD` | Default admin password | "admin123" |

## Docker Deployment

1. **Build image:**
   ```bash
   docker build -t aws-exam-prep-backend .
   ```

2. **Run container:**
   ```bash
   docker run -p 8000:8000 aws-exam-prep-backend
   ```

## Development

### Project Structure
- **Models**: Database entities with relationships
- **Schemas**: Request/response validation models
- **Services**: Business logic and data operations
- **Endpoints**: HTTP route handlers
- **Core**: Configuration and shared utilities

### Adding New Features
1. Create model in `app/models/`
2. Define schemas in `app/schemas/`
3. Implement business logic in `app/services/`
4. Create endpoints in `app/api/endpoints/`
5. Register routes in `app/api/api_v1.py`

### Database Migrations
The application automatically creates tables on startup. For production, consider using Alembic for proper migrations.

## Production Considerations

- Use PostgreSQL instead of SQLite
- Set strong `SECRET_KEY`
- Configure proper CORS origins
- Use environment variables for sensitive data
- Implement proper logging
- Add rate limiting
- Use HTTPS
- Monitor application health