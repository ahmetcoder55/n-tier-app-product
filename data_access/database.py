from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from core.config import settings

engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False},  # SQLite için gerekli
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# Dependency Injection: Her istekte yeni bir DB oturumu açar, iş bitince kapatır
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()