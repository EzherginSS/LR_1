# Corporate Data Analytics Platform (CDAP)

**Лабораторные работы №1–2** — Git, Docker, Docker Compose.

---

## Информация о студенте

- **ФИО:** _указать_
- **Группа:** _указать_
- **Вариант:** 13

---

## Бизнес-задача

**Категория данных:** Ритейл (Retail)

Прогнозирование спроса на сезонные товары на основе исторических данных о транзакциях и продажах. Модель Prophet в контейнере.

Источник данных: [Online Retail II UCI](https://archive.ics.uci.edu/ml/datasets/Online+Retail+II) / Kaggle Retail.

---

## Структура проекта

```
CDAP/
├── data/                      # Сырые данные (bind mount, не в Git)
├── notebooks/                 # Jupyter-ноутбуки
├── src/
│   ├── __init__.py
│   ├── loader.py              # ETL-скрипт (init-контейнер)
│   └── requirements-loader.txt
├── docs/                      # Скриншоты и документация
├── app.py                     # Streamlit-дашборд с Prophet
├── Dockerfile                 # Образ для analytics_app
├── Dockerfile.loader          # Образ для loader (init)
├── docker-compose.yml         # Оркестрация 3 сервисов
├── requirements.txt           # Зависимости app
├── setup.py                   # Упаковка проекта (ЛР1)
├── .dockerignore              # Исключения для Docker
├── .env.example               # Шаблон переменных окружения
├── .gitignore
└── README.md
```

---

## Архитектура (ЛР2)

```
┌──────────────┐     ┌──────────────┐     ┌──────────────────┐
│   db         │     │   loader     │     │  analytics_app   │
│  PostgreSQL  │◄────│  ETL-скрипт  │     │  Streamlit +     │
│  16-alpine   │     │  (init)      │     │  Prophet         │
│              │◄────┼──────────────┼─────│                  │
└──────┬───────┘     └──────────────┘     └────────┬─────────┘
       │  pgdata (volume)                          │ :8501
       └───────────────────────────────────────────┘
                   backend-network
```

| Сервис | Описание | Порт |
|--------|----------|------|
| `db` | PostgreSQL 16 (alpine), healthcheck через `pg_isready` | 5432 |
| `loader` | Init-контейнер: читает CSV → загружает в БД, завершается | — |
| `analytics_app` | Streamlit-дашборд + Prophet прогноз | 8501 |

---

## Запуск

```bash
# 1. Скопировать .env
cp .env.example .env

# 2. Запустить все сервисы
docker-compose up --build

# 3. Открыть дашборд
# http://localhost:8501
```

---

## Docker Best Practices (ЛР2)

- Фиксированный базовый образ: `python:3.10-slim`
- Непривилегированный пользователь (UID 1000)
- Объединённые RUN-команды, очистка кэша (`--no-cache-dir`, `rm -rf /var/lib/apt/lists/*`)
- Кэширование слоёв: `requirements.txt` копируется до исходного кода
- `.dockerignore` исключает `.venv`, `.git`, `__pycache__`, `*.csv`
- Пароли вынесены в `.env`, не захардкожены
- Named volume `pgdata` для персистентности БД
- Bind mount `./data:/data:ro` для сырых данных (только чтение)
- Healthcheck для PostgreSQL (`pg_isready`)
- Init-контейнер `loader` с `condition: service_healthy`
- Изолированная сеть `backend-network`

---

## Стратегия ветвления — GitHub Flow

```
main ← dev ← feature/data-loader     (ЛР1)
main ← feature/docker-setup          (ЛР2)
```

---

## Скриншоты

Скриншоты выполнения (`docker ps`, логи, дашборд) находятся в папке [`docs/`](./docs/).
