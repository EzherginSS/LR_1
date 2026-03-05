# Фиксированная версия базового образа
FROM python:3.10-slim

# Установка системных зависимостей (объединённый RUN, очистка кэша)
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        build-essential \
        libpq-dev \
        curl \
    && rm -rf /var/lib/apt/lists/*

# Создание непривилегированного пользователя (UID 1000)
RUN useradd --create-home --uid 1000 appuser

WORKDIR /app

# Сначала копируем только requirements — для кэширования слоёв
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код (после установки зависимостей)
COPY src/ ./src/
COPY app.py .

# Переключаемся на непривилегированного пользователя
USER appuser

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=10s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
