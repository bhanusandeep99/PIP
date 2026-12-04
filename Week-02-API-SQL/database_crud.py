from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_URL = "postgresql+psycopg://postgres:<password>@localhost:5432/pipdatabase"
engine = create_engine(db_URL)
sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
