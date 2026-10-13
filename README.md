# QA_GR3 — Автоматизированный тестовый проект

## 📋 Описание

Учебный проект по автоматизации тестирования на Python.
Содержит примеры API-тестов и UI-тестов (Selenium).

**Клонирован из репозитория:** [VistaLauks/QA_GR3](https://github.com/VistaLauks/QA_GR3)

## 📂 Структура проекта

```text
QA_GR3/
├── api_tests/                  # API-тесты (requests)
│   ├── __init__.py
│   └── test_api.py
├── selenium_tests/             # UI-тесты (Selenium)
│   ├── fixtures/               # фикстуры (conftest.py)
│   │   └── __init__.py
│   ├── locators/               # локаторы элементов
│   │   └── __init__.py
│   └── __init__.py
├── venv/                       # виртуальное окружение
├── .gitignore
├── pytest.ini                  # настройки pytest
├── README.md                   # документация
└── requirements.txt            # зависимости
```

## 🛠️ Технологии

- **Python 3.13**
- **pytest** — фреймворк для тестирования
- **requests** — для API-тестов
- **Selenium** — для UI-тестов
- **webdriver-manager** — автоустановка драйверов браузера

## 🚀 Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone https://github.com/dfisenk0/QA_GR3_dfisenk0.git
cd QA_GR3_solution
```

### 2. Создать виртуальное окружение

```bash
python -m venv venv
```

**Активировать:**

Windows:
```bash
venv\Scripts\activate
```

Linux/macOS:
```bash
source venv/bin/activate
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Запустить тесты

**Все тесты:**
```bash
pytest
```

**Только API-тесты:**
```bash
pytest api_tests/ -v
```

**Только UI-тесты:**
```bash
pytest selenium_tests/ -v
```

## 📊 Результаты тестирования

```
collected 7 items

api_tests/test_api.py::TestPosts::test_get_all_posts PASSED           [ 14%]
api_tests/test_api.py::TestPosts::test_get_single_post PASSED         [ 28%]
api_tests/test_api.py::TestPosts::test_get_nonexistent_post PASSED    [ 42%]
api_tests/test_api.py::TestPosts::test_create_post PASSED             [ 57%]
api_tests/test_api.py::TestPosts::test_update_post PASSED             [ 71%]
api_tests/test_api.py::TestPosts::test_delete_post PASSED             [ 85%]
api_tests/test_api.py::TestPosts::test_response_time PASSED           [100%]

============================== 7 passed in 5.21s ==============================
```

## 👤 Автор

**Дмитрий (dfisenk0)**
- GitHub: [@dfisenk0](https://github.com/dfisenk0)

## 📄 Лицензия

Учебный проект. Свободное использование в образовательных целях.
