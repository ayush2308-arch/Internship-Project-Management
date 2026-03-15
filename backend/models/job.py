from sqlalchemy import Column,Integer,String
from database.db import Base

class Job(Base):

    __tablename__="jobs"

    id=Column(Integer,primary_key=True)
    title=Column(String)
    description=Column(String)
    skills=Column(String)
    company_id=Column(Integer)