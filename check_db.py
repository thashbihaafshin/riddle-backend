from sqlalchemy.orm import Session
from database import SessionLocal
from models import Riddle

db = SessionLocal()
count = db.query(Riddle).count()
print(f"✅ Database has {count} riddles")

# Show first 3
riddles = db.query(Riddle).limit(3).all()
for r in riddles:
    print(f"Q: {r.question}")
    print(f"A: {r.answer}\n")

db.close()
