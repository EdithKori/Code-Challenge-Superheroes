
# Code Challenge: Superheroes API

Small Flask app modeling heroes, powers, and their associations.

Quickstart
- Install: pipenv install --dev && pipenv shell (or use a venv + pip)
- Seed DB: python seed.py
- Run: python app.py (defaults to port 5555)

API (summary)
- GET /heroes — list heroes (id, name, super_name)
- GET /heroes/:id — hero with nested hero_powers and power data
- GET /powers — list powers
- GET /powers/:id — single power
- PATCH /powers/:id — update description (JSON: { "description": "..." })
- POST /hero_powers — create association (JSON: { "strength", "hero_id", "power_id" })

Notes
- Validation errors return 400.
- Uses DATABASE_URL or SQLite app.db by default.

```<!-- filepath: /home/user/Development/code/phase-4/Code-Challenge-Superheroes/README.md -->
<!-- ...existing code... -->

# Code Challenge: Superheroes API

