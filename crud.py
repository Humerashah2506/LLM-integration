from sqlalchemy.orm import Session
from models import Chat

def create_chat(db: Session, session_id: int, question: str, answer: str):
    chat = Chat(
        session_id=session_id,
        question=question,
        answer=answer
    )
    db.add(chat)
    db.commit()
    db.refresh(chat)
    return chat

def get_chats(db: Session):
    return db.query(Chat).all()

def get_chats_by_session(db: Session, session_id: int):
    return db.query(Chat).filter(Chat.session_id == session_id).all()
