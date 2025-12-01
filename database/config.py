from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

database_url = 'postgresql+psycopg2://postgres:12345678@localhost:5432/minishop'

engine = create_engine(database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()