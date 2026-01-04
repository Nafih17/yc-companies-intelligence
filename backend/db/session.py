from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:1234@localhost:5432/yc_intelligence"

engine = create_engine(DATABASE_URL, echo=True)
sessionlocal = sessionmaker(bind=engine)
