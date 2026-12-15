# Lesson 10 — PageObject + Allure

Проект с PageObject-паттерном и разметкой тестов Allure.

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск тестов с формированием отчёта

```bash
pytest --alluredir=allure-results
```

## Просмотр сформированного отчёта

```bash
allure serve allure-results
```
Команда генерирует отчёт во временной директории и автоматически открывает его в браузере.
