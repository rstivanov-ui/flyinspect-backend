from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FlyInspect API")

from fastapi.middleware.cors import CORSMiddleware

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

@app.post("/api/request")
def create_request(data: schemas.RequestCreate, db: Session = Depends(get_db)):
    req = models.Request(
        object_name=data.objectName,
        object_type=data.objectType,
        address=data.address,
        area=data.area,
        goal=data.goal,
        urgency=data.urgency,
        notes=data.notes,
        contact_name=data.contactName,
        contact=data.contact
    )
    db.add(req)
    db.commit()
    db.refresh(req)

    print("НОВАЯ ЗАЯВКА:", req.object_name, req.contact)

    return {"status": "ok", "id": req.id}

@app.get("/api/requests")
def list_requests(db: Session = Depends(get_db)):
    rows = db.query(models.Request).order_by(models.Request.created_at.desc()).all()
    return [
        {
            "id": r.id,
            "created_at": getattr(r, "created_at", None),
            "objectName": r.object_name,
            "objectType": r.object_type,
            "address": r.address,
            "area": r.area,
            "goal": r.goal,
            "urgency": r.urgency,
            "notes": r.notes,
            "contactName": r.contact_name,
            "contact": r.contact,
        }
        for r in rows
    ]

import os
import uvicorn

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)


