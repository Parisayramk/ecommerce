from app.database import engine

try:
    with engine.connect() as conn:
        print("DB connection OK")
except Exception as e:
    print("DB connection failed:", e)
