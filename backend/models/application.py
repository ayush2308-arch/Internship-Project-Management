from sqlalchemy import Column, Integer, String, Float, ForeignKey
from database.db import Base


class Application(Base):

    __tablename__ = "applications"

    id = Column(Integer, primary_key=True)

    # student info
    student_name = Column(String, nullable=False)
    student_skills = Column(String, nullable=False)
    resume = Column(String)

    # relation
    job_id = Column(Integer, ForeignKey("jobs.id"))

    # NLP match score
    match_score = Column(Float)