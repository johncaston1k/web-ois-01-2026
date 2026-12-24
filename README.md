# Практика 7. Формы и права доступа

[Условие](docs-hw/homework-07.md) · [Отчёт](docs/hw-07.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-07)

Сделал регистрацию с автоматическим входом. Для создания и редактирования мероприятия использовал [одну форму](web/app/components/EventForm.vue). На странице мероприятия организатор может посмотреть, кто записался.

Проверял на новой базе в Linux с Chrome и Node.js. Для опыта с кешем скрипт `cache.sh` на время включает `swr: 60`.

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
bash cache.sh
```
