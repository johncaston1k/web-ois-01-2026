# Практика 6. Афиша и страницы клубов

[Условие](docs-hw/homework-06.md) · [Отчёт](docs/hw-06.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-06)

Добавил страницы клубов и фильтр на ближайшие семь дней. Заодно закрыл доступ по прямой ссылке к мероприятиям, которые ещё не прошли модерацию.

Для сравнения двух вариантов главной страницы использовал [measure.sh](measure.sh). Скрипт временно отключает SSR и возвращает исходные настройки. Замеры запускал в Linux с Chrome, Node.js и npm.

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
curl -s -o /dev/null -w 'Guest HTTP %{http_code}\n' localhost:3000/events/4
bash measure.sh
docker compose restart web
curl -fsS --retry 35 --retry-all-errors --retry-delay 2 http://localhost:3000/ >/dev/null
node check.cjs
```
