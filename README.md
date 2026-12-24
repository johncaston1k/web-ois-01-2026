# Практика 3. Запросы и ограничения PostgreSQL

[Условие](docs-hw/homework-03.md) · [Отчёт](docs/hw-03.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-03)

Проверка рассчитана на пустую учебную базу.

## Команды проверки

В чистом окружении с Docker Compose и Python 3 выполните из корня проекта следующие команды.

```bash
test -f .env || cp .env.example .env
docker compose up -d --wait db
docker compose exec -T db psql -U webois -d webois -v ON_ERROR_STOP=1 -f /db/schema.sql -f /db/seed.sql
python3 db/check.py
```
