# Практика 2. Клубы и поиск мероприятий

[Условие](docs-hw/homework-02.md) · [Проверки](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-02)

Добавил создание, переименование и удаление клубов. Например, если у клуба есть мероприятия, удалить его не получится. В ответе API будет указано, сколько мероприятий за ним числится.

На афише можно искать по названию и одновременно выбирать аудиторию. В [Swagger](http://localhost:8000/docs) это параметры `q` и `room_id`. После перезапуска сервера данные сбрасываются.

## Как запустить и проверить

Команды запускаю из папки проекта с установленным Docker Compose.

```bash
docker compose up -d --build
curl -fsS --retry 15 --retry-all-errors --retry-delay 2 http://localhost:8000/openapi.json >/dev/null
docker compose exec -T api python - < check.py
```
