# task-management-dashboard
Task Management Dashboard
# Project and Task Management System

## Overview
This Project and Task Management System is a robust backend application built to help users efficiently organize their workflows, projects, and daily tasks. Built with modern Python web frameworks, the system offers secure authentication, password recovery mechanisms, and full CRUD (Create, Read, Update, Delete) capabilities for projects and their associated tasks.

> **Note:** The frontend included in this repository (HTML/CSS/JS via Jinja2 templates) is a simple, lightweight implementation intended purely for demonstration purposes. The primary focus of this project is the backend architecture, API design, and database integrations.

## Detailed Features
* **Asynchronous Backend**: Leverages FastAPI and `asyncpg` for high-performance, non-blocking database operations.
* **Secure User Authentication**: Features JWT (JSON Web Token) based authentication. Passwords are securely hashed using `bcrypt`.
* **OTP Password Recovery**: Users can request a One-Time Password (OTP) to reset their password if forgotten. OTPs have a strict expiration time for enhanced security.
* **Project Management**: Authenticated users can create multiple distinct projects, keeping their tasks logically separated.
* **Task Tracking**: Inside each project, users can create tasks, assign statuses ("To Do", "In Progress", "Done"), and track updates in real-time.
* **Relational Database Integrity**: Uses SQLAlchemy ORM to manage relationships between Users, Projects, Tasks, and OTP records with proper cascading deletes.

## Tech Stack
* **Backend**: FastAPI, Python 3.11+
* **Database**: PostgreSQL (Asynchronous via `asyncpg`)
* **ORM**: SQLAlchemy (AsyncSession)
* **Authentication**: JWT, python-jose, bcrypt
* **Data Validation**: Pydantic v2
* **Frontend Demo**: Jinja2 Templates, HTML5, CSS3, Vanilla JavaScript

## Folder Structure
The project follows a modular, domain-driven directory structure for scalability and maintainability:

```text
.
├── app/
│   ├── api/                    # Application programming interfaces organized by domain
│   │   ├── auth/               # Authentication endpoints, schemas, and services (login, signup, OTP)
│   │   ├── deps.py             # Shared API dependencies (e.g., getting DB sessions, current user)
│   │   ├── projects/           # Project management endpoints, schemas, and CRUD services
│   │   └── tasks/              # Task management endpoints, schemas, and CRUD services
│   ├── core/                   # Core application configuration
│   │   ├── config.py           # Environment variable loading using pydantic-settings
│   │   ├── database.py         # SQLAlchemy engine and AsyncSession setup
│   │   ├── exceptions.py       # Custom application exceptions and error handling
│   │   └── security.py         # Password hashing and JWT generation
│   ├── main.py                 # FastAPI application instantiation, exception handlers, and Jinja2 routes
│   ├── models.py               # SQLAlchemy declarative base models (User, Project, Task, OTP)
│   └── utils.py                # Helper functions (e.g., random OTP generator)
├── static/
│   └── css/                    # Stylesheets for the frontend UI
├── templates/                  # Jinja2 HTML templates (dashboard, login, signup, password reset)
├── .env                        # Environment variables (DB credentials, secret keys)
└── requirements.txt            # Project dependencies
```

## API Endpoints
The backend exposes a fully documented RESTful API. Below are the primary endpoints available:

### Authentication (`/api/auth`)
* `POST /api/auth/signup` - Register a new user.
* `POST /api/auth/login` - Authenticate a user and receive a JWT access token.
* `POST /api/auth/forget-password` - Generate an OTP for a forgotten password.
* `POST /api/auth/reset-password` - Verify OTP and set a new password.
* `POST /api/auth/change-password` - Change the password for an already authenticated user.

### Projects (`/api/projects`)
* `GET /api/projects/` - Retrieve a list of all projects owned by the authenticated user.
* `GET /api/projects/{project_id}` - Retrieve details of a specific project.
* `POST /api/projects/` - Create a new project.
* `PATCH /api/projects/{project_id}` - Update an existing project's name or description.
* `DELETE /api/projects/{project_id}` - Delete a project and all its associated tasks.

### Tasks (`/api/projects/{project_id}/tasks`)
* `GET /api/projects/{project_id}/tasks/` - Retrieve all tasks within a specific project.
* `GET /api/projects/{project_id}/tasks/{task_id}` - Retrieve a specific task.
* `POST /api/projects/{project_id}/tasks/` - Add a new task to a project.
* `PATCH /api/projects/{project_id}/tasks/{task_id}` - Update a task's title, description, or status.
* `DELETE /api/projects/{project_id}/tasks/{task_id}` - Delete a task.

## Installation and Setup

**1. Clone the repository:**
```bash
git clone <your-repository-url>
cd task-management-dashboard
```

**2. Create and activate a virtual environment:**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

**3. Install the dependencies:**
```bash
pip install -r requirements.txt
```

**4. Configure Environment Variables:**
Create a `.env` file in the root directory with your PostgreSQL database credentials and security keys:
```env
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DB_NAME=postgres
SECRET_KEY=your_super_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
OTP_DIGITS=6
OTP_EXPIRE_MINUTES=15
```

**5. Run the Application:**
The application uses SQLAlchemy to automatically create the necessary database tables upon startup. Start the FastAPI server using Uvicorn:
```bash
uvicorn app.main:app --reload
```

**6. Access the App:**
* **Demo Frontend Web UI**: Open your browser and navigate to `http://127.0.0.1:8000/`.
* **Interactive API Docs (Swagger UI)**: Navigate to `http://127.0.0.1:8000/docs` to test the API endpoints directly.