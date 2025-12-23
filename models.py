from sqlalchemy import Column, Integer, String
from database import Base

class Riddle(Base):
    __tablename__ = "riddles"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(String, nullable=False)
    answer = Column(String, nullable=False)
