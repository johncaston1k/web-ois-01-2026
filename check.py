import httpx

client = httpx.Client(base_url="http://localhost:8000/api/")


def test(method, url, code, name=None):
    r = client.request(method, url, json={"name": name} if name is not None else None)
    print(method, url, r.status_code)
    assert r.status_code == code, r.text
    if r.content:
        return r.json()


for name in [" ", "x", "x"*101]:
    test("POST", "clubs", 422, name)
club = test("POST", "clubs", 201, "  Театр  ")
assert club["name"] == "Театр"
url = f"clubs/{club['id']}"
test("POST", "clubs", 409, "театр")
test("PATCH", url, 409, "IT-КЛУБ")
assert test("PATCH", url, 200, "Сцена")["name"] == "Сцена"
assert "1" in test("DELETE", "clubs/1", 409)["detail"]
test("DELETE", url, 204)
test("DELETE", url, 404)
test("PATCH", url, 404, "Музыка")
for q in ["x", "x"*51]:
    test("GET", "events?q="+q, 422)
query = "events?room_id=1&q=ПОИСК&club_id=1&size=1"
assert test("GET", query, 200)["total"] == 1
assert test("GET", query+"&page=2", 200)["items"] == []
assert test("GET", "events?room_id=2&q=поиск", 200)["total"] == 0
