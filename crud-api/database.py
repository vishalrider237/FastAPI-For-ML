from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

MYSQL_URL = "mysql+pymysql://root:Vishal9743@localhost:3306/fastapi_db"

engine = create_engine(
    MYSQL_URL,
    echo=True,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()#it hepls sqlalchemy to map datamodels to database tables


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()