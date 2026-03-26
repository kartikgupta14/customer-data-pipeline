import os
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL is None:
    DATABASE_URL = "postgresql://postgres:password@postgres:5432/customer_db"

for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        conn = engine.connect()
        conn.close()
        print("DB Connected")
        break
    except Exception as e:
        print("Waiting for DB..")
        time.sleep(2)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()