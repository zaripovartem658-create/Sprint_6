# Sprint 6 — UI tests for Yandex Scooter

Автотесты учебного сервиса на Selenium, pytest и Allure с Page Object Model. URL стенда хранится в `config.py`; страницы, базовая страница и локаторы разделены по файлам.

## Требования

- Python 3.10 или новее
- Mozilla Firefox
- Java 8+ и Allure Report CLI 2.x для HTML-отчёта

## Установка

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Selenium Manager скачивает подходящий geckodriver при первом запуске тестов.

## Запуск тестов

```powershell
pytest -v --alluredir allure-results
```

## Allure-отчёт

```powershell
allure generate allure-results --clean -o allure-report
allure open allure-report
```

`allure-results` содержит исходные результаты прогона, `allure-report` — HTML-отчёт.

## Сценарии

- FAQ: проверка текста ответа для каждого из восьми вопросов.
- Заказ: полный успешный сценарий для двух наборов данных с каждой кнопки «Заказать».
- Логотипы: переход на главную страницу Самоката и открытие главной страницы Дзена.

