# Selenium + Python: учебный проект по автоматизации тестирования

Учебный проект по курсу Stepik «Автоматизация тестирования с помощью Selenium и Python».

В проекте реализованы:
- паттерн Page Object (`pages/`): базовая страница, главная, страница логина и страница товара;
- позитивные и негативные UI-тесты для интернет-магазина `http://selenium1py.pythonanywhere.com`;
- параметризация языка интерфейса через `pytest --language=...`;
- примеры решения заданий модуля 2 (`module2/`).

## Структура

- `conftest.py` — фикстура `browser` и опция `--language`;
- `pages/` — Page Object классы и локаторы;
- `test_main_page.py` — тесты главной страницы;
- `test_product_page.py` — тесты страницы товара;
- `test_items.py` — тест наличия кнопки добавления в корзину для выбранного языка;
- `module2/` — домашние задания из модуля 2.

## Соответствие заданиям Stepik

- **3.1 (Git/GitHub):** репозиторий с осмысленной историей коммитов, `README.md` и решениями задач предыдущего модуля в `module2/`.
- **3.6 (параметризация языка):** `conftest.py` с опцией `--language` и фикстурой `browser`; `test_items.py` с проверкой кнопки добавления в корзину.
- **4.3 (финальный проект Page Object):** `pages/` (Page Object и локаторы в `pages/locators.py`), `test_main_page.py`, `test_product_page.py`, `pytest.ini`, `requirements.txt`.

## Установка и запуск

```bash
pip install -r requirements.txt
pytest --language=es test_items.py
pytest -v --tb=line --language=en -m need_review
pytest test_main_page.py test_product_page.py
```

Требуется установленный Google Chrome и ChromeDriver, доступный в `PATH`.
