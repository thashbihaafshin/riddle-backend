import json
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Riddle

def seed_riddles():
    # Open JSON file
    with open('riddles.json', 'r') as f:
        riddles_data = json.load(f)
    
    # Create DB session
    db = SessionLocal()
    
    # Clear existing riddles (if any)
    db.query(Riddle).delete()
    
    # Insert new riddles
    for riddle_data in riddles_data:
        riddle = Riddle(
            question=riddle_data['question'],
            answer=riddle_data['answer']
        )
        db.add(riddle)
    
    # Commit changes
    db.commit()
    print(f"✅ Seeded {len(riddles_data)} riddles into riddles.db")
    
    db.close()

if __name__ == "__main__":
    seed_riddles()
