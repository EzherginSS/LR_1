"""
loader.py — модуль загрузки данных из Kaggle Retail.
Категория: Ритейл.
"""

import os


DATA_SOURCE_URL = "https://www.kaggle.com/datasets/mashlyn/online-retail-ii-uci"
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def download_data(url=DATA_SOURCE_URL, dest_dir=DATA_DIR):
    """Загружает набор данных по указанному URL и сохраняет в data/."""
    os.makedirs(dest_dir, exist_ok=True)
    filename = os.path.join(dest_dir, "retail_data.csv")

    # TODO: реализовать загрузку через kaggle API
    print(f"Загрузка данных из {url}...")
    print(f"Сохранение в {filename}")
    return filename


def load_data(filepath=None):
    """Читает загруженный файл и возвращает данные."""
    if filepath is None:
        filepath = os.path.join(DATA_DIR, "retail_data.csv")

    # TODO: реализовать чтение через pandas
    print(f"Чтение данных из {filepath}...")
    return None


if __name__ == "__main__":
    path = download_data()
    data = load_data(path)
    print("Загрузка завершена.")
