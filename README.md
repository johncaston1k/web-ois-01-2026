# Практика 3. Запросы и ограничения PostgreSQL

[Условие](docs-hw/homework-03.md) · [Отчёт](docs/hw-03.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-03)

В [queries.sql](db/queries.sql) собрал пять запросов. В [схему базы](db/schema.sql) добавил теги и отзывы. В конце проверки два подключения к PostgreSQL пытаются записать одного студента на одно мероприятие.

Для запуска нужна пустая база, иначе данные из `seed.sql` добавятся повторно.

## Как запустить и проверить

Команды запускаю из папки проекта с установленным Docker Compose и Python 3.

```bash
test -f .env || cp .env.example .env
docker compose up -d --wait db
docker compose exec -T db psql -U webois -d webois -v ON_ERROR_STOP=1 -f /db/schema.sql -f /db/seed.sql
python3 db/check.py
```
