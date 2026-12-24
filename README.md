# Практика 5. Личный кабинет и администрирование

[Условие](docs-hw/homework-05.md) · [Отчёт](docs/hw-05.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-05)

В личном кабинете можно посмотреть свои записи, отменить их и сменить пароль. В админку добавил журнал действий. Отдельно проверил, что после смены пароля старые сессии перестают работать.

Для тестов нужна новая база, так как скрипт меняет пароль и записи демопользователя. В локальной версии сайт работает по HTTP, поэтому в `.env` стоит `COOKIE_SECURE=0`.

## Как запустить и проверить

Команды запускаю из папки проекта с установленным Docker Compose и Make.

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
