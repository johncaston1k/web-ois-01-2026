# Веб-ориентированные информационные системы

Морозов Артём Владимирович, ПИ 23_02

Каждую практику я делал в отдельной ветке. За основу брал код с соответствующего занятия, поэтому для проверки конкретной работы достаточно открыть её ветку.

| Практическая работа | Материалы | Проверка |
|---|---|---|
| [1. Справочники клубов и аудиторий](https://github.com/johncaston1k/web-ois-01-2026/tree/hw-01) | [Условие](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-01/docs-hw/homework-01.md) · [ТЗ](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-01/tz.md) | [Actions](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-01) |
| [2. Управление клубами и поиск](https://github.com/johncaston1k/web-ois-01-2026/tree/hw-02) | [Условие](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-02/docs-hw/homework-02.md) · [Тесты](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-02/check.py) | [Actions](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-02) |
| [3. Запросы PostgreSQL, теги и отзывы](https://github.com/johncaston1k/web-ois-01-2026/tree/hw-03) | [Условие](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-03/docs-hw/homework-03.md) · [Отчёт](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-03/docs/hw-03.md) | [Actions](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-03) |
| [4. Отмена записи, свободные места и миграции](https://github.com/johncaston1k/web-ois-01-2026/tree/hw-04) | [Условие](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-04/docs-hw/homework-04.md) · [Отчёт](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-04/docs/hw-04.md) | [Actions](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-04) |
| [5. Сессии, смена пароля и журнал](https://github.com/johncaston1k/web-ois-01-2026/tree/hw-05) | [Условие](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-05/docs-hw/homework-05.md) · [Отчёт](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-05/docs/hw-05.md) | [Actions](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-05) |
| [6. Страницы клубов, фильтрация и Lighthouse](https://github.com/johncaston1k/web-ois-01-2026/tree/hw-06) | [Условие](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-06/docs-hw/homework-06.md) · [Отчёт](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-06/docs/hw-06.md) | [Actions](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-06) |
| [7. Регистрация, редактирование и права доступа](https://github.com/johncaston1k/web-ois-01-2026/tree/hw-07) | [Условие](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-07/docs-hw/homework-07.md) · [Отчёт](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-07/docs/hw-07.md) | [Actions](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-07) |
| [8. Обновление мест и зрителей через SSE](https://github.com/johncaston1k/web-ois-01-2026/tree/hw-08) | [Условие](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-08/docs-hw/homework-08.md) · [Отчёт](https://github.com/johncaston1k/web-ois-01-2026/blob/hw-08/docs/hw-08.md) | [Actions](https://github.com/johncaston1k/web-ois-01-2026/actions?query=branch%3Ahw-08) |

## Как запустить вторую практику

```bash
git clone --branch hw-02 --single-branch https://github.com/johncaston1k/web-ois-01-2026.git hw-02
cd hw-02
docker compose up --build
```

Для остальных работ команды есть в README каждой ветки. Перед переходом к следующей практике нужно остановить контейнеры командой `docker compose down`, так как у проектов совпадают имена контейнеров и порты.

Для работ с PostgreSQL лучше брать отдельные папки с разными именами, чтобы Docker Compose создал для каждой работы свою базу. Часть тестов меняет данные.

[Исходные материалы курса](https://github.com/konstantinakseonovtgu/web-ois-01-2026/tree/dev/docs-hw)
