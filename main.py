from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Riddle
import random

app = FastAPI()

# CORS for ALL (laptop + Expo Go + emulators)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/api/riddles/random")
def get_random_riddle(db: Session = Depends(get_db)):
    
    total = db.query(Riddle).count()
    random_id = random.randint(0, total - 1)
    riddle = db.query(Riddle).offset(random_id).first()
    
    return {"question": riddle.question, "id": riddle.id}

@app.get("/api/riddles/answer/{riddle_id}")
def get_riddle_answer(riddle_id: int, db: Session = Depends(get_db)):
    
    riddle = db.query(Riddle).filter(Riddle.id == riddle_id).first()
    return {"answer": riddle.answer}
