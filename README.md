# Практика 7. Формы и права доступа

[Условие](docs-hw/homework-07.md) · [Отчёт](docs/hw-07.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-07)

Проверка рассчитана на новую тестовую базу, Linux, Chrome и Node.js. Для эксперимента с кешем используется временное правило SWR.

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
bash cache.sh
```
