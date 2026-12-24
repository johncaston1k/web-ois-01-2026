import httpx
from app.db import SessionLocal
from app.models import Event, Registration
from sqlalchemy import select
from datetime import datetime, timedelta, timezone

c = httpx.Client(follow_redirects=True, base_url="http://localhost:8000/api/events/")
assert [e["free_seats"] for e in c.get("?size=20").json()["items"]] == [38,63,1]
assert c.get("1").json()["free_seats"] == 38
url = "1/registrations/4"
with SessionLocal() as db:
    e = db.get(Event, 1)
    original = e.starts_at, e.ends_at
    def move(start):
        e.starts_at, e.ends_at = start, start + timedelta(hours=2)
        db.commit()

    move(datetime.now(timezone.utc) - timedelta(days=10))
    assert c.delete(url).status_code == 409
    move(datetime.now(timezone.utc) + timedelta(days=100))
    assert c.delete(url).status_code == 204
    assert c.get("1").json()["free_seats"] == 39
    assert c.delete(url).status_code == 404
    assert c.post(url).status_code == 201
    assert c.get("1").json()["free_seats"] == 38
    assert sorted(db.scalars(select(Registration.status).filter_by(event_id=1,user_id=4))) == ["active","cancelled"]
    e.starts_at, e.ends_at = original
    db.commit()
    assert sorted(t.name for t in e.tags) == ["IT", "лекция"]
print("Проверены 38/63/1, отмена и повторная запись")
