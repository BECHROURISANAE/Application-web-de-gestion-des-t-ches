# Application web de gestion des tâches
Stack : React + TypeScript, Django REST Framework, PostgreSQL.

## Démarrage rapide
Backend : `cd backend && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && python manage.py migrate && python manage.py runserver`
Frontend : `cd frontend && npm install && npm run dev`
API : http://localhost:8000/api/tasks/ — Frontend : http://localhost:5173

Avec Docker : `docker compose up --build` (backend + PostgreSQL).
Tests backend : `cd backend && python manage.py test`.
Projet de démonstration : configurez une vraie authentification et des secrets avant toute mise en production.
