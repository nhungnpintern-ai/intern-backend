# Intern Backend Training

Simple backend project for intern training.

## Setup & Run

### Create virtual environment
python -m venv venv

### Activate venv
- Windows: venv\Scripts\activate


### Run server
uvicorn app.main:app --reload

### Health check
GET /api/health
