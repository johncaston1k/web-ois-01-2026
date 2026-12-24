import asyncio
from datetime import datetime, timedelta, timezone

import httpx


async def main():
    async with httpx.AsyncClient(follow_redirects=True, base_url="http://localhost:8000/api/events", timeout=15) as client:
        for i in range(3):
            start = datetime.now(timezone.utc) + timedelta(days=30+i)
            body = dict(club_id=1, room_id=1, capacity=10, starts_at=start.isoformat(),
                        ends_at=(start + timedelta(hours=1)).isoformat())
            responses = await asyncio.gather(*(
                client.post("", json=dict(body, title=f"Семинар {j}")) for j in range(3)
            ))
            print([(r.status_code, r.json().get("detail")) for r in responses])
            assert sorted(r.status_code for r in responses) == [201, 409, 409]
            for r in responses:
                if r.status_code == 201:
                    await client.delete(str(r.json()["id"]))


if __name__ == "__main__":
    asyncio.run(main())
