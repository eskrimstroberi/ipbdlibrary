from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import time

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:1234@postgres:5432/tugas-ipbd"

# Retry connect (biar nunggu postgres ready)
for i in range(10):
    try:
        engine = create_engine(SQLALCHEMY_DATABASE_URL)
        conn = engine.connect()
        conn.close()
        print("✅ Database connected!")
        break
    except Exception as e:
        print(f"⏳ Waiting for database... ({i+1}/10)", e)
        time.sleep(2)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()