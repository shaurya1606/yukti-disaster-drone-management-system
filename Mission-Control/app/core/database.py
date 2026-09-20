from sqlmodel import SQLModel, create_engine, Session
from app.core.config import settings

sqlite_url = f"sqlite:///{settings.DATABASE_PATH.replace(chr(92), '/') }"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, echo=False, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
