# Personal Calendar

Персональный веб-сервис, объединяющий календарь событий, отслеживание привычек, новости и развлекательные функции.

## Возможности

- **Регистрация и авторизация** — создание аккаунта и вход в систему.
- **Профиль пользователя** — дата рождения, возраст, знак зодиака и интересы.
- **Личный календарь** — создание и просмотр событий.
- **Привычки** — добавление привычек и отметка выполнения.
- **Новости** — получение актуальных новостей с внешних источников.
- **Персонализация новостей** — подбор материалов по интересам пользователя.
- **Обратная связь** — возможность отметить новость как интересную или неинтересную.
- **Гороскоп** — получение гороскопа на выбранную дату.
- **Таро** — случайная карта с описанием.
- **Кубик** — генерация случайного числа от 1 до 6.
- **История** — просмотр сохранённых результатов.

## Технологии

### Backend
- Python
- Django
- Django REST Framework
- PostgreSQL
- Token Authentication

### Frontend
- HTML5
- CSS3
- JavaScript

### Инструменты
- Docker
- Docker Compose
- Git

## Запуск проекта

### 1. Клонирование репозитория

```bash
git clone <REPOSITORY_URL>
cd personal_calendar
```

### 2. Создание файла окружения

```bash
cp .env.example .env
```

При необходимости измени значения переменных в `.env`.

### 3. Запуск через Docker

```bash
docker compose up --build
```

Docker автоматически создаст базу данных, применит миграции и запустит Django.

### 4. Открытие приложения

Перейди по адресу:

http://127.0.0.1:8000/

## API

Основные API-маршруты:

| Метод | Endpoint | Назначение |
|---|---|---|
| POST | `/api/v1/users/register/` | Регистрация |
| POST | `/api/v1/users/login/` | Авторизация |
| GET | `/api/v1/users/profile/` | Получение профиля |
| GET, POST | `/api/v1/habits/` | Работа с привычками |
| POST | `/api/v1/habits/{id}/complete/` | Отметка выполнения привычки |
| GET, POST | `/api/v1/calendar/events/` | Работа с событиями |
| GET | `/api/v1/news/` | Получение новостей |
| POST | `/api/v1/news/refresh/` | Обновление новостей |
| GET | `/api/v1/entertainment/horoscope/` | Гороскоп |
| POST | `/api/v1/entertainment/tarot/` | Карта Таро |
| POST | `/api/v1/entertainment/dice/` | Бросок кубика |

Для защищённых маршрутов требуется токен авторизации.

## Структура проекта

```text
personal_calendar/
├── calendar_app/
├── entertainment/
├── habits/
├── news/
├── users/
├── config/
├── templates/
├── static/
│   ├── css/
│   └── js/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── manage.py
```

## Автор

Python Backend Developer

Проект разработан с использованием Django REST Framework и PostgreSQL.
# News_Project
