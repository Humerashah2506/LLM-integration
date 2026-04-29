from sqlalchemy import Column, Integer, String
from database import Base



class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, index=True)
    question = Column(String, nullable=False)
    answer = Column(String, nullable=False)