from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, Float

import config

user = config.DB_USER
password = config.DB_PASSWORD
host = config.DB_HOST
port = config.DB_PORT
db_name = config.DB_NAME

engine = create_engine(f"mysql+mysqlconnector://{user}:{password}@{host}/{db_name}")

db_session = scoped_session(
    sessionmaker(autocommit=False, autoflush=False, bind=engine)
)

Base = declarative_base()

# 直接DBにUser.find_by_id()のようにアクセスできるようにする
Base.query = db_session.query_property()
