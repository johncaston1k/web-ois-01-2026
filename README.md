# Практика 2. Клубы и поиск мероприятий

[Условие](docs-hw/homework-02.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-02)

Документация доступна в [Swagger UI](http://localhost:8000/docs). Данные хранятся в памяти до перезапуска API.

## Команды проверки

В чистом окружении с Docker Compose и Python 3 выполните из корня проекта следующие команды.

```bash
docker compose up -d --build
curl -fsS --retry 15 --retry-all-errors --retry-delay 2 http://localhost:8000/openapi.json >/dev/null
docker compose exec -T api python - < check.py
```
