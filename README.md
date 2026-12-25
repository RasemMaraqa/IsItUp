# IsItUp

A lightweight website uptime monitoring tool built with Python and FastAPI.

## Features

- Continuous website monitoring
- HTTP status codes and response time tracking
- Uptime statistics and monitoring history
- REST API and web dashboard
- Automated testing

## Tech Stack

Python, FastAPI, SQLAlchemy, SQLite, Requests, Pytest, Docker.

## Getting Started

### Docker

    docker compose up --build

### Local Setup

    pip install -r requirements.txt
    python init_db.py

Run in separate terminals:

    python monitor.py

    uvicorn main:app --reload

## Usage

- API documentation: http://localhost:8000/docs
- Dashboard: http://localhost:8000/dashboard

Register websites through the API. The monitoring worker automatically checks them and stores their results in a shared SQLite database.

## Testing

    python -m pytest -v

