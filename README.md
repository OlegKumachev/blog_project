# Blog Project

Учебный блог на Django (OTUS): посты, пользователи, комментарии — CRUD через generic CBV, тесты, разделение настроек по средам, env-переменные, логирование, стatica/media, деплой в Docker (Gunicorn + Nginx).

## Стек

- Python 3.14, Django 6.1
- uv — менеджер зависимостей и окружения
- SQLite (dev), Gunicorn + Nginx (prod, Docker)
- django-environ — конфигурация через `.env`

## Структура

```
blog_app/            — приложение: модели, CBV, шаблоны, статика, тесты
blog_project/
└── settings/        — base.py / development.py / production.py
Dockerfile           — образ приложения (uv + gunicorn)
docker-compose.yml   — web + nginx
nginx/nginx.conf     — раздача статики/media, прокси на gunicorn
.env                 — секреты (в git не попадает)
.env.example         — шаблон переменных окружения
```

## Локальный запуск

Требуется [uv](https://docs.astral.sh/uv/).

```bash
# 1. Зависимости
uv sync

# 2. Конфигурация: скопировать шаблон и заполнить
cp .env.example .env
# SECRET_KEY=<сгенерировать>, DEBUG=True, ALLOWED_HOSTS=127.0.0.1,localhost
# сгенерировать ключ:
uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

# 3. Миграции и суперпользователь
uv run python manage.py migrate
uv run python manage.py createsuperuser

# 4. Запуск
uv run python manage.py runserver
# http://127.0.0.1:8000/
```

## Тесты

```bash
uv run python manage.py test
```

## Запуск в Docker (production-настройки)

```bash
docker compose up --build -d
# http://localhost:8080/

docker compose logs -f web   # логи
docker compose down          # остановка
```

Nginx отдаёт `/static/` и `/media/`, остальные запросы проксирует на Gunicorn (порт 8080 → 80).

## Примечания

- БД — SQLite внутри контейнера: данные живут между перезапусками, но теряются при `docker compose down --volumes`.
- Раздача статики в dev — `django.contrib.staticfiles`; в Docker — Nginx из volume.
- Русская локализация включена (`LANGUAGE_CODE = "ru"`).
