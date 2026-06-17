# Mid-Level E-Commerce API (FastAPI + MySQL)

Overview
- FastAPI backend providing CRUD for `products` table in MySQL.

Quickstart
1. Create the database and table using the SQL script:

```sql
-- Run from MySQL shell or a client
SOURCE db_init.sql;
```

2. Copy `.env.example` to `.env` and update DB credentials.

3. Create a virtualenv and install dependencies:

```bash
python -m venv .venv
.
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

4. Run the app:

```bash
uvicorn app.main:app --reload --port 8000
```

5. Test with Postman using `postman_collection.json` or curl.

Push to GitHub
1. Initialize repo and push:

```bash
git init
git add .
git commit -m "Initial FastAPI e-commerce API"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

Notes
- The app will attempt to create tables on startup using the configured DB connection.
- Handle credentials carefully; don't commit real `.env` files.
