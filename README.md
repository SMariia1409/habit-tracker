# Трекер привычек (Django)

Веб-приложение для учёта привычек: создание, просмотр, изменение, удаление, ежедневные отметки, серии дней, поиск и фильтр по категориям, регистрация и вход.

## Модели
- `Category` - категория (Здоровье, Учёба, Финансы, Другое)
- `Habit` - привычка (связь с `Category` и `User`)
- `Completion` - отметка выполнения (связь с `Habit`)

## Запуск
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # по желанию, для /admin/
python manage.py runserver
```
Откройте http://127.0.0.1:8000/ и зарегистрируйтесь.

## Структура
- `config/settings.py` - настройки, БД (`db.sqlite3`)
- `config/urls.py` - главные маршруты
- `habits/models.py` - модели
- `habits/forms.py` - формы и серверная валидация
- `habits/views.py` - логика страниц (CRUD)
- `habits/urls.py` - маршруты приложения
- `habits/admin.py` - админ-панель
- `templates/` - HTML-шаблоны
- `static/css/styles.css` - стили

## Где хранятся данные
В файле `db.sqlite3` в корне проекта (создаётся командой `migrate`).
## Где хранятся данные
Данные хранятся в файле db.sqlite3 (база SQLite), он создается командой migrate.
## Автор
Учебный проект, Мария Шабанова, группа УДМО 01-26
## Как остановить сервер
Чтобы остановить сервер, нужно нажать Ctrl+C в терминале