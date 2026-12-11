# Aasha Backend

The backend of **Aasha** is built using Flask (Python) and provides REST APIs for the Flutter mobile application.

It manages application data, database operations, and communication between the mobile application and the PostgreSQL database. The backend is designed to support cultural heritage sites, street artworks, multimedia assets, and user information.

## 1. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Backend programming language |
| Flask | REST API framework |
| Flask-SQLAlchemy | Object Relational Mapper (ORM) |
| PostgreSQL 17 | Relational database |
| Psycopg 3 | PostgreSQL database adapter |
| Flask-Migrate | Database schema migrations |
| Alembic | Database migration engine |
| python-dotenv | Environment variable management |
| Flask-CORS | Cross-Origin Resource Sharing |
| Gunicorn | Production WSGI server |
| pytest | Backend testing framework |

## 2. Project Structure

```text
backend/
│
├── app/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── heritage_site.py
│   │   ├── street_artwork.py
│   │   ├── media_asset.py
│   │   └── user.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── health.py
│   │   ├── heritage_sites.py
│   │   ├── street_artworks.py
│   │   ├── media_assets.py
│   │   └── user_routes.py
│   │
│   ├── __init__.py
│   ├── config.py
│   └── extensions.py
│
├── openapi.yaml
├── requirements.txt
├── run.py
└── README.md
```

**Directory responsibilities:**

- `app/`: Main Flask application package.
- `app/models/`: SQLAlchemy database models representing application entities.
- `app/routes/`: Flask blueprints containing REST API endpoints.
- `config.py`: Application configuration and database settings.
- `extensions.py`: Initialization of Flask extensions such as SQLAlchemy and Flask-Migrate.
- `__init__.py`: Application factory and blueprint registration.
- `openapi.yaml`: API specification.
- `requirements.txt`: Python dependencies.
- `run.py`: Local development entry point.

## 3. Prerequisites

The following software is required:

- Ubuntu 24.04 LTS or compatible Linux distribution
- Python 3.13 or compatible version
- pip
- PostgreSQL 17 or compatible version
- Git

Check your installations:

```bash
python3 --version
pip3 --version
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

For a fresh development environment, open the PostgreSQL shell:

```bash
sudo -u postgres psql
```

Create a dedicated database user:

```sql
CREATE USER aasha_admin WITH PASSWORD 'YOUR_STRONG_PASSWORD';
```

Create the database:

```sql
CREATE DATABASE aasha_db OWNER aasha_admin;
```

Exit PostgreSQL:

```sql
\q
```

Test the connection:

```bash
psql -h localhost -U aasha_admin -d aasha_db
```

Enter the password when prompted.

**Note:** The current development environment uses the existing `cbr_heritage` database. A separate `aasha_db` database can be configured when establishing an independent database environment.

Never use the PostgreSQL `postgres` superuser account for application database connections.

## 5. Backend Environment Setup

Clone the repository:

```bash
git clone <REPOSITORY_URL>
cd aasha/backend
```

### Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the environment.

For Bash:

```bash
source .venv/bin/activate
```

For Fish shell:

```fish
source .venv/bin/activate.fish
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

The backend uses environment variables to configure its database connection.

Create a `.env` file in the backend directory.

Example configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=aasha_db
DB_USER=aasha_admin
DB_PASSWORD=your_password
```

Update the values according to your PostgreSQL configuration.

**Security guidelines:**

- Never commit `.env` to Git.
- Never expose database passwords or credentials.
- Use `.env.example` to document the required variables without including secrets.

## 7. Running the Backend

Make sure the virtual environment is activated and you are inside the `backend/` directory.

Start the development server:

```bash
python run.py
```

The Flask development server will be available at:

```text
http://127.0.0.1:5000
```

Stop the server using `Ctrl+C`.

## 8. API Endpoints

The backend currently provides REST API endpoints for the following resources.

### Health Check

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Check application and database connectivity |

Test using cURL:

```bash
curl http://127.0.0.1:5000/api/health
```

### Heritage Sites

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/heritage-sites` | Retrieve all heritage sites |
| GET | `/api/heritage-sites/<id>` | Retrieve a heritage site by ID |
| POST | `/api/heritage-sites` | Create a heritage site |
| PUT | `/api/heritage-sites/<id>` | Update a heritage site |
| DELETE | `/api/heritage-sites/<id>` | Delete a heritage site |

### Street Artworks

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/street-artworks` | Retrieve all street artworks |
| GET | `/api/street-artworks/<id>` | Retrieve a street artwork by ID |
| POST | `/api/street-artworks` | Create a street artwork |
| PUT | `/api/street-artworks/<id>` | Update a street artwork |
| DELETE | `/api/street-artworks/<id>` | Delete a street artwork |

### Media Assets

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/media-assets` | Retrieve all media assets |
| GET | `/api/media-assets/<id>` | Retrieve a media asset by ID |
| POST | `/api/media-assets` | Create a media asset |
| PUT | `/api/media-assets/<id>` | Update a media asset |
| DELETE | `/api/media-assets/<id>` | Delete a media asset |

### Users

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/users` | Retrieve all users |
| GET | `/api/users/<id>` | Retrieve a user by ID |
| POST | `/api/users` | Create a user |
| PUT | `/api/users/<id>` | Update a user |
| DELETE | `/api/users/<id>` | Delete a user |

The endpoints above describe the intended CRUD operations. Refer to the actual route implementations and `openapi.yaml` for the current request and response formats.

## 9. Database Migrations

Aasha uses Flask-Migrate and Alembic to manage database schema changes.

Migration setup and initialization are part of the upcoming database management work.

The planned migration structure is:

```text
database/
└── migrations/
```

Once migration configuration has been verified, the following commands can be used from the backend directory:

Initialize migrations (only once):

```bash
flask db init --directory ../database/migrations
```

Generate a migration:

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

**Important:** Do not initialize migrations again if the migration directory already exists. Commit migration files to Git so developers share the same schema history.

## 10. Development Guidelines

- Keep the virtual environment isolated inside `backend/.venv/`.
- Store credentials and configuration in `.env`.
- Never commit `.env`, passwords, API keys, or AWS credentials.
- Use `.env.example` to document required environment variables.
- Use SQLAlchemy models for database operations.
- Keep API routes organized using Flask blueprints.
- Use Flask-Migrate for database schema changes.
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

The backend testing framework is pytest.

Run the test suite using:

```bash
pytest
```

Test files and test configurations will be organized as the testing implementation progresses.

## 13. Production Deployment

The production backend is intended to use:

- Ubuntu Server
- Gunicorn as the WSGI server
- Nginx as a reverse proxy
- PostgreSQL as the database
- AWS EC2 for hosting

Authentication, external integrations such as Amazon S3 and Amazon Cognito, and production deployment configurations will be documented as these features are implemented.

---

**Aasha Backend — Community-Based Digital Storytelling of Heritage and Street Art in Kathmandu and Penang.**