"""После запуска docker compose up --build выполнить python3 check_api.py."""
import json
from urllib.error import HTTPError
from urllib.request import urlopen


def check(path, expected=200):
    try:
        response = urlopen("http://localhost:8000" + path, timeout=10)
    except HTTPError as error:
        response = error
    with response:
        body = json.load(response)
        assert response.status == expected, (path, response.status, body)
        print(path, response.status)
        return body


if __name__ == "__main__":
    clubs = check("/api/clubs")
    assert len(clubs) >= 3
    for club in clubs:
        assert check(f"/api/clubs/{club['id']}") == club
    assert check("/api/clubs/999", 404)["detail"]
    assert check("/api/clubs/abc", 422)["detail"]
    rooms = check("/api/rooms")
    assert rooms and all({"id", "name", "building", "capacity"} <= r.keys() for r in rooms)
    assert check("/api/health")["status"] == "ok"
    print("Все проверки пройдены")
