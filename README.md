# Практика 4. Регистрации и миграции

[Условие](docs-hw/homework-04.md) · [Отчёт](docs/hw-04.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-04)

Используйте чистую тестовую БД. Проверка отката удаляет таблицы тегов вместе с их содержимым.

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
docker compose exec -T api python -m scripts.test4
docker compose exec -T api python scripts/race_rooms.py
docker compose exec -T api alembic downgrade -1
docker compose exec -T db psql -U webois -Atc "select to_regclass('tags'),to_regclass('event_tags'),count(*) from events"
make migrate
docker compose exec -T db psql -U webois -Atc "select to_regclass('tags'),to_regclass('event_tags'),count(*) from events"
docker compose logs api | grep -E 'Engine SELECT|GET /api/events' | head -15 || true
```
