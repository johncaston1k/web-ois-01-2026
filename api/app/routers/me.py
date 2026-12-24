from fastapi import APIRouter
from sqlalchemy import select
from app.auth import CurrentUser
from app.db import SessionDep
from app.models import Event, Registration, Room

router = APIRouter(prefix="/api/me")


@router.get("/registrations", summary="Мои активные записи")
def registrations(user: CurrentUser, session: SessionDep):
    query = (select(Event.id.label("event_id"), Event.title, Event.starts_at, Room.name.label("room"))
             .select_from(Registration).join(Registration.event).join(Event.room)
             .where(Registration.user_id == user.id, Registration.status == "active")
             .order_by(Event.starts_at, Event.id))
    return session.execute(query).mappings().all()
