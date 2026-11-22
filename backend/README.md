# Aasha Backend

The backend of **Aasha** is built using Flask (Python) and provides REST APIs for the Flutter mobile application.

It handles application business logic, database operations, authentication, and communication with external services such as Amazon S3 and Amazon Cognito.

## 1. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming language |
| Flask | REST API framework |
| Flask-SQLAlchemy | Object Relational Mapper (ORM) |
| PostgreSQL 16 | Relational database |
| Psycopg 3 | PostgreSQL database adapter |
| Flask-Migrate | Database schema migrations |
| python-dotenv | Environment variable management |
| Flask-CORS | Cross-Origin Resource Sharing |
| Gunicorn | Production WSGI server |
| pytest | Backend testing |

## 2. Project Structure

```text
backend/
├── app/
│   ├── __init__.py
│   ├── extensions.py
│   ├── routes.py
│   └── models.py
│
├── tests/
│
├── .venv/
├── .env
├── .env.example
├── requirements.txt
├── run.py
└── README.md
```

**Directory responsibilities:**

- `app/`: Flask application, API routes, database models, and extensions.
- `tests/`: Backend test cases.
- `.venv/`: Isolated Python environment (not committed to Git).
- `.env`: Local environment variables and credentials (not committed to Git).
- `.env.example`: Example environment configuration without secrets.
- `requirements.txt`: Python dependencies.
- `run.py`: Local development entry point.

Database migration files will be maintained separately under `database/migrations/` at the repository root.

## 3. Prerequisites

The following software is required:

- Ubuntu 24.04 LTS or compatible Linux distribution
- Python 3.12 or later
- pip
- PostgreSQL 16 or compatible version
- Git

Check your Python installation:

```bash
python3 --version
pip3 --version
```

Check PostgreSQL:

```bash
psql --version
```

## 4. PostgreSQL Setup

Install PostgreSQL on Ubuntu:

```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
```

Check whether the PostgreSQL service is running:

```bash
sudo systemctl status postgresql
```

Check database clusters:

```bash
pg_lsclusters
```

### Create the application database

Open the PostgreSQL shell:

```bash
sudo -u postgres psql
```

Create a dedicated database user:

```sql
CREATE USER aasha_user WITH PASSWORD 'YOUR_STRONG_PASSWORD';
```

Create the database:

```sql
CREATE DATABASE aasha_db OWNER aasha_user;
```

Exit PostgreSQL:

```sql
\q
```

Test the connection:

```bash
psql -h localhost -U aasha_user -d aasha_db
```

Enter the password when prompted.

**Security note:** Never use the PostgreSQL `postgres` superuser account for application database connections.

## 5. Backend Environment Setup

Clone the repository and navigate to the backend directory:

```bash
git clone <REPOSITORY_URL>
cd aasha/backend
```

### Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the virtual environment.

For Fish shell:

```fish
source .venv/bin/activate.fish
```

For Bash:

```bash
source .venv/bin/activate
```

Verify the environment:

```bash
which python
python --version
which pip
```

The Python and pip paths should point to `backend/.venv/`.

### Install dependencies

```bash
pip install -r requirements.txt
```

## 6. Environment Variables

Copy the example when setting up a new environment:

```bash
cp .env.example .env
```

Then update the values in `.env`.

## 7. Running the Backend

Make sure the virtual environment is activated and you are inside the `backend/` directory.

Start the development server:

```bash
python run.py
```

The Flask development server will run at:

```text
http://127.0.0.1:5000
```

The server can be stopped using `Ctrl+C`.

## 8. API Health Checks

The backend currently provides two health-check endpoints.

### Application health

**Endpoint:**

```http
GET /api/health
```

Test using curl:

```bash
curl http://127.0.0.1:5000/api/health
```

Expected response:

```json
{
  "message": "Aasha backend is running",
  "status": "healthy"
}
```

### Database health

**Endpoint:**

```http
GET /api/db-health
```

Test using curl:

```bash
curl http://127.0.0.1:5000/api/db-health
```

Expected response:

```json
{
  "database": "connected",
  "status": "healthy"
}
```

## 9. Database Migrations

Aasha uses Flask-Migrate (Alembic) to manage database schema changes.

Migration files will be maintained in:

```text
database/
└── migrations/
```

The migration commands should be executed from the `backend/` directory with the virtual environment activated.

Initialize migrations (only once):

```bash
flask db init --directory ../database/migrations
```

Generate a migration after changing database models:

```bash
flask db migrate --directory ../database/migrations -m "Describe schema changes"
```

Apply migrations:

```bash
flask db upgrade --directory ../database/migrations
```

Check migration history:

```bash
flask db history --directory ../database/migrations
```

**Important:** Do not initialize migrations again if the migration directory already exists. Commit migration files to Git so that all developers share the same database schema history.

## 10. Development Guidelines

- Keep the virtual environment isolated inside `backend/.venv/`.
- Store credentials and configuration in `.env`.
- Never commit `.env`, passwords, API keys, or AWS credentials.
- Use `.env.example` to document required environment variables.
- Use SQLAlchemy models instead of writing database operations directly into API routes.
- Use Flask-Migrate for database schema changes.
- Keep API routes organized and maintainable.
- Write tests for new API endpoints and backend functionality.
- Do not connect the Flutter application directly to PostgreSQL. All database access must go through the Flask REST API.

## 11. Updating Dependencies

After installing a new Python package:

```bash
pip install <package-name>
```

Update the dependency list:

```bash
pip freeze > requirements.txt
```

Other developers can install the updated dependencies using:

```bash
pip install -r requirements.txt
```

## 12. Running Tests

Run the backend test suite using:

```bash
pytest
```

Test files should be placed inside the `tests/` directory.

## 13. Production Deployment

The production backend is intended to use:

- Ubuntu Server
- Gunicorn as the WSGI server
- Nginx as a reverse proxy
- PostgreSQL as the database
- AWS EC2 for hosting

Production deployment configuration will be documented separately as the deployment setup is implemented.

---

**Aasha Backend — Community-Based Digital Storytelling of Heritage and Street Art in Kathmandu and Penang.**