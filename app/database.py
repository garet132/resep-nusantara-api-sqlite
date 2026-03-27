import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

# Deteksi environment Leapcell
IS_LEAPCELL = os.environ.get('LEAPCELL_ENV') or 'LEAPCELL' in os.environ

if IS_LEAPCELL:
    # Di Leapcell, gunakan /tmp untuk database (satu-satunya folder writable)
    DB_PATH = '/tmp/resep_nusantara.db'
else:
    # Di lokal, gunakan folder proyek
    DB_PATH = './resep_nusantara.db'

DATABASE_URL = f"sqlite:///{DB_PATH}"

print(f"📁 Database path: {DB_PATH}")  # Untuk debugging di log

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()