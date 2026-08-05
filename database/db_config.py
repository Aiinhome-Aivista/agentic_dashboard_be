import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, scoped_session

# Load environment variables from .env file
load_dotenv()

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_PORT = os.getenv("MYSQL_PORT", 3306)
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_NAME = os.getenv("MYSQL_NAME")

import urllib.parse

# URL-encode the password because it contains special characters like '@'
ENCODED_PASSWORD = urllib.parse.quote_plus(MYSQL_PASSWORD) if MYSQL_PASSWORD else ""

# Create connection string for MySQL
if MYSQL_NAME:
    DATABASE_URL = f"mysql+pymysql://{MYSQL_USER}:{ENCODED_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_NAME}"
else:
    # Fallback to connect to the server without a specific database
    DATABASE_URL = f"mysql+pymysql://{MYSQL_USER}:{ENCODED_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/"

# Setup SQLAlchemy engine and session
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Use scoped_session for thread-safety in Flask
db_session = scoped_session(SessionLocal)

Base = declarative_base()
Base.query = db_session.query_property()

def init_db():
    # Import schema here to ensure models are registered with Base before creating
    import database.schema
    Base.metadata.create_all(bind=engine)
