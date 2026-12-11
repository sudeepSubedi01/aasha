# Aasha

**Community-Based Digital Storytelling of Heritage and Street Art in Kathmandu and Penang**

Aasha is a community-based digital storytelling project focused on documenting, preserving, and sharing the cultural heritage and street art of Kathmandu, Nepal, and Penang, Malaysia, through digital technologies.

The project aims to make local heritage and street art more accessible and engaging by combining community-contributed stories, multimedia content, mobile technology, and interactive experiences.

## Repository Structure

The repository is organized into separate directories for the mobile application, backend services, database management, machine learning work, and collected data.

```text
aasha/
│
├── frontend/                  # Flutter mobile application
│   ├── lib/
│   ├── android/
│   ├── ios/
│   ├── web/
│   ├── test/
│   ├── pubspec.yaml
│   └── README.md
│
├── backend/                   # Flask REST API
│   ├── app/
│   │   ├── models/            # Database models
│   │   ├── routes/            # API endpoints
│   │   ├── config.py
│   │   ├── extensions.py
│   │   └── __init__.py
│   ├── openapi.yaml
│   ├── requirements.txt
│   ├── run.py
│   └── README.md
│
├── database/                  # Database management
│   ├── database-schema.sql
│   ├── queries.sql
│   ├── seed-data.sql
│   └── README.md
│
├── data/                      # Research and collected datasets
│   └── README.md
│
├── README.md
└── Project-Context.md
```

*Note: The machine learning (`ml/`) directory and database migration directory will be added as their development progresses.*

## Getting Started

To set up the development environment, follow the README instructions in the respective directories.

### 1. Clone the repository

```bash
git clone <REPOSITORY_URL>
cd aasha
```

### 2. Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Follow the instructions in [`frontend/README.md`](frontend/README.md) to configure Flutter and run the mobile application.

### 3. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Follow the instructions in [`backend/README.md`](backend/README.md) to configure the Python environment, install dependencies, configure PostgreSQL, and run the Flask server.

### 4. Database Setup

The project uses PostgreSQL for data storage.

Database schema, SQL queries, and seed data are maintained in the `database/` directory.

Refer to [`database/README.md`](database/README.md) for database-related instructions.

### 5. Machine Learning Setup

Machine learning experiments, notebooks, datasets, and model development will be maintained in the `ml/` directory as development progresses.

A dedicated README will be added when the ML environment is established.

## Acknowledgement

This project is part of the **CBR Seed Program**, supported by **SOI Asia**.

---

**Aasha — Community-Based Digital Storytelling of Heritage and Street Art in Kathmandu and Penang.**
