from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from .models import Event
from .schemas import EventResponse, EventCreate
from .db import get_db
from sqlalchemy.exc import IntegrityError

app = FastAPI()

@app.get("/events/{event_id}", response_model=EventResponse)
async def get_event(event_id: str, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.event_id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return EventResponse(
        event_id=event.event_id,
        type=event.type,
        payload=event.payload,
        status="ok"
    )

@app.post("/events", response_model=EventResponse)
async def create_event(event: EventCreate, db: Session = Depends(get_db)):
    db_event = Event(
        event_id=event.event_id,
        type=event.type,
        payload=event.payload
    )

    db.add(db_event)

    try:
        db.commit()
        db.refresh(db_event)
        return EventResponse(
            event_id=db_event.event_id,
            type=db_event.type,
            payload=db_event.payload,
            status="created"
        )
    except IntegrityError:
        db.rollback()
        existing = db.query(Event).filter(Event.event_id == event.event_id).first()
        return EventResponse(
            event_id=existing.event_id,
            type=existing.type,
            payload=existing.payload,
            status="duplicate"
        )