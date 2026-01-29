from sqlmodel import create_engine, Session
from contextlib import contextmanager

DATABASE_URL = f"mysql+pymysql://root:root@localhost/sample_db"

engine = create_engine(DATABASE_URL, echo=True)


@contextmanager
def get_session():
    with Session(engine) as session:
        yield session
