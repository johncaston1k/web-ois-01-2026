# Практика 5. Личный кабинет и администрирование

[Условие](docs-hw/homework-05.md) · [Отчёт](docs/hw-05.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-05)

Тест меняет демо-данные. Запускайте его только на новой учебной базе. COOKIE_SECURE=0 предназначен для локального HTTP.

## Команды проверки

В чистом окружении с Docker Compose и Python 3 выполните из корня проекта следующие команды.

```bash
test -f .env || cp .env.example .env
docker compose up -d --wait db
echo SQL_ECHO=1 >> .env
docker compose up -d --build api
make migrate
make db-seed
curl -fsS --retry 20 --retry-delay 2 --retry-all-errors localhost:8000/openapi.json >/dev/null
docker compose exec -T api python test5.py
docker compose logs api | grep -E 'Engine SELECT|GET /api/me/registrations' | head -23 || true
```
