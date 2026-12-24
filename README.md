# Практика 8. События SSE

[Условие](docs-hw/homework-08.md) · [Отчёт](docs/hw-08.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-08)

На странице мероприятия видно, сколько осталось мест и сколько вкладок с этим мероприятием сейчас открыто. Оба числа обновляются без перезагрузки.

Проверял в Chrome через Playwright. Нужны Node.js и отдельная база с демоданными. Тест меняет лимит мест и статус мероприятия. Пауза примерно на минуту нужна для проверки скрытой вкладки.

## Как запустить и проверить

Команды запускаю из папки проекта с установленным Docker Compose и Make.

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
