from sqlalchemy import Column,Integer,String
from database.db import Base

class User(Base):

    __tablename__="users"

    id=Column(Integer,primary_key=True)
    name=Column(String)
    email=Column(String,unique=True)
    password=Column(String)
    role=Column(String) # student/company
    skills=Column(String)