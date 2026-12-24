import asyncio
from datetime import datetime, timedelta, timezone
import httpx
from sqlalchemy import select
from app.db import SessionLocal
from app.models import Event, User, AuditLog
from app.admin import DatabaseAudit, Journal, EventAdmin
from sqladmin.audit import AuditEntry
from starlette.requests import Request
from app.main import app


def client():
    return httpx.Client(base_url="http://localhost:8000/api/", timeout=15)


a, b = client(), client()
mine = "me/registrations"
cancel = "events/1/registrations/me"
assert a.get(mine).status_code == a.delete(cancel).status_code == 401
login = dict(email="anna@web-ois.local", password="webois-demo")
for c in (a, b):
    assert c.post("auth/login", json=login).status_code == 201
assert [r["event_id"] for r in a.get(mine).json()] == [1,3]
with SessionLocal() as db:
    e = db.get(Event, 1)
    original = e.starts_at, e.ends_at
    for days, status in [(-100,409), (100,204)]:
        e.starts_at = datetime.now(timezone.utc) + timedelta(days=days)
        e.ends_at = e.starts_at + timedelta(hours=2)
        db.commit()
        assert a.delete(cancel).status_code == status
    assert a.delete(cancel).status_code == 404
    assert [r["event_id"] for r in a.get(mine).json()] == [3]
    e.starts_at, e.ends_at = original
    db.commit()

new = "test-only-long-password"
for old, pwd, code in [("bad",new,400), (login["password"],"short",422), (login["password"],new,204)]:
    assert a.post("auth/password",json=dict(old_password=old,new_password=pwd)).status_code == code
print("Сессии", a.get(mine).status_code,b.get(mine).status_code)
assert a.get(mine).status_code == 200 and b.get(mine).status_code == 401
with SessionLocal() as db:
    assert db.get(User,4).password_hash.startswith("$argon2")
for i in range(5):
    if i == 2:
        assert b.post("auth/login", json=dict(login,password=new)).status_code == 201
    assert b.post("auth/login", json=dict(login,password="bad")).status_code == 401
r = b.post("auth/login",json=dict(login,password=new))
print(r.status_code, r.text)
assert r.status_code == 429
assert not any((Journal.can_create, Journal.can_edit, Journal.can_delete))
req = Request({"type":"http","method":"GET","scheme":"http","path":"/admin/",
               "headers":[(b"host",b"localhost")],"router":app.router,
               "session":{"user_id":1},"query_string":b"pks=4"})
asyncio.run(DatabaseAudit().log(AuditEntry(action="update",identity="club",pk="1",changes={"name":"Test"}),req))
view = EventAdmin()
asyncio.run(view._set_status(req,"rejected"))
with SessionLocal() as db:
    e = db.get(Event,4)
    assert e.status == "pending"
    e.reject_reason = "Нужно уточнить время"
    db.commit()
asyncio.run(view._set_status(req,"rejected"))
with SessionLocal() as db:
    assert db.get(Event,4).status == "rejected"
    assert list(db.scalars(select(AuditLog.action).order_by(AuditLog.id))) == ["update","rejected"]
print("Журнал и отклонение проверены")
