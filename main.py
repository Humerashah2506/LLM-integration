from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from crud import create_chat, get_chats, get_chats_by_session
import models
from database import engine, get_db
from schemas import ChatRequest
from ai import ask_doctor

from dotenv import load_dotenv
load_dotenv()

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Medical Assistant")




@app.post("/ask")
def ask(request: ChatRequest, db: Session = Depends(get_db)):
    try:
        past_chats = get_chats_by_session(db, request.session_id)
        answer = ask_doctor(request.question, past_chats)
        create_chat(db, request.session_id, request.question, answer)
        return {"answer": answer}
    except Exception as e:
        return {"error": f"An error occurred: {str(e)}"}




@app.get("/chats")
def all_chats(db: Session = Depends(get_db)):
    return get_chats(db)