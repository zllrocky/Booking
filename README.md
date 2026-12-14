# Hotel Booking Platform API (Pet Project)

Backend REST API for hotel and room reservations built as a personal learning project to practice asynchronous FastAPI architecture, layered design (`Router → Service → DAO`), payment webhooks, and background task queues.

## Key Features

- **Authentication & Authorization:** JWT-based authentication (`PyJWT`, Argon2 password hashing) with role separation for users, hotel partners (`partnerships`), and administrators (`admin`).
- **Hotels, Rooms & Bookings:** CRUD and search workflows organized into modular layers (`Router → Service → DAO → ORM Model`).
- **Online Payments:** Experimental Stripe Checkout integration and webhook handling (`payments`) for booking confirmation.
- **Background & Scheduled Tasks:** Celery worker for asynchronous SMTP email notifications and Celery Beat scheduler running every 15 minutes to cancel expired unpaid bookings.
- **API Documentation:** Interactive OpenAPI/Swagger UI available at `/docs`.

## Tech Stack

- **Backend:** Python 3.12, FastAPI, Uvicorn
- **Database & Migrations:** PostgreSQL 15, SQLAlchemy 2.0 (async via `asyncpg`), Alembic
- **Broker & Background Workers:** Redis 7, Celery (Worker & Beat)
- **Payments & Validation:** Stripe SDK, Pydantic v2, Pydantic Settings, `phonenumbers`
- **Containerization:** Docker & Docker Compose (`db`, `redis`, `migrate`, `backend`, `celery_worker`, `celery_beat`)

## Project Structure

```text
├── app/
│   ├── admin/             # Admin endpoints, schemas, and services
│   ├── auth/              # JWT authentication and password hashing
│   ├── booking/           # Reservation logic, DAO, models, and routes
│   ├── dao/               # Base asynchronous Data Access Object
│   ├── hotels/            # Hotel management module
│   ├── partnerships/      # Hotel partner requests module
│   ├── payments/          # Stripe payment processing and webhooks
│   ├── rooms/             # Room inventory and availability module
│   ├── tasks/             # Celery app, periodic beat schedule, and email templates
│   ├── users/             # User profile management
│   ├── config.py          # Pydantic environment configuration
│   ├── database.py        # Async SQLAlchemy engine and session setup
│   ├── dependencies.py    # FastAPI dependency injection
│   └── main.py            # Application entry point and router registration
├── migrations/            # Alembic database migration versions
├── Dockerfile             # Application container image
├── docker-compose.yaml    # Multi-container orchestration
├── requirements.txt       # Python dependencies
└── .env.example           # Environment variables template
```

## Getting Started (Docker Compose)

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/zllrocky/Booking.git](https://github.com/zllrocky/Booking.git)
   cd Booking
   ```

2. **Configure environment variables:**
   Copy `.env.example` to `.env` and fill in your credentials:
   ```bash
   cp .env.example .env
   ```

3. **Build and start all services:**
   ```bash
   docker compose up -d --build
   ```
   Docker Compose waits for PostgreSQL and Redis healthchecks, applies Alembic migrations (`migrate`), and starts the FastAPI server (`backend`), `celery_worker`, and `celery_beat`.

4. **Explore the API:**
   Open Swagger UI in your browser: `http://127.0.0.1:8000/docs`