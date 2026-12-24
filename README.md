# Практика 8. События SSE

[Условие](docs-hw/homework-08.md) · [Отчёт](docs/hw-08.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-08)

Тест на новой базе использует Chrome и Node.js, меняет демо-события и ждёт минуту для проверки скрытой вкладки.

## Команды проверки

В чистом окружении с Docker Compose и Python 3 выполните из корня проекта следующие команды.

```bash
test -f .env || cp .env.example .env
docker compose up -d --wait db
docker compose up -d --build api
make migrate
make db-seed
curl -fsS --retry 20 --retry-delay 2 --retry-all-errors localhost:8000/openapi.json >/dev/null
docker compose up -d --build web
curl -fsS --retry 40 --retry-all-errors --retry-delay 2 http://localhost:3000/ >/dev/null
npm install --prefix /tmp/web-check playwright
export NODE_PATH=/tmp/web-check/node_modules
node check.cjs
```
