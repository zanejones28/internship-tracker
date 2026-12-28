# Internship Application Tracker

A full-stack web application for managing internship applications,
tracking interviews, and monitoring application outcomes.

Built with Python, Flask, SQLite, HTML, CSS, and Docker.

## Features

- Create, view, edit, and delete internship applications
- Filter applications by status
- Track interview dates and application deadlines
- View dashboard statistics for applications, interviews, and offers
- Maintain persistent SQLite storage across container recreation
- Validate user input and use parameterized SQL queries

## Technologies

| Technology | Purpose |
|------------|---------|
| Python | Backend logic |
| Flask | Web server and routing |
| SQLite | Persistent relational database |
| SQL | Database queries and CRUD operations |
| HTML/CSS | User interface |
| Jinja2 | Dynamic HTML rendering |
| Docker | Application containerization |
| Docker Compose | Container configuration |
| Git | Version control |
| unittest | Automated testing |

## Getting Started

### Run with Docker

Install Docker Desktop and ensure the Docker engine is running.

From the project directory, run:

```bash
docker compose up --build -d
```

Open http://localhost:5000 in your browser.

To stop and remove the container:

```bash
docker compose down
```

Application data persists in the local data directory through
a Docker bind mount.

### Run Locally

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies and start the application:

```bash
pip install -r requirements.txt
python app.py
```

## Automated Testing

Run the test suite:

```bash
python -m unittest -v
```

Six automated tests cover application creation, editing,
deletion, filtering, homepage rendering, and input validation.

Tests use temporary SQLite databases to isolate test records
from existing application data.

## Project Structure

    internship-tracker/
    ├── app.py
    ├── test_app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── compose.yaml
    ├── templates/
    │   ├── index.html
    │   └── form.html
    └── static/
        └── style.css

## Author

Zane Jones
Computer Science — California State University, Long Beach