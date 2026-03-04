"""
loader.py — модуль загрузки данных для проекта CDAP.
Поддерживает загрузку из UCI Repository и Kaggle.
Категория: Ритейл.
"""

import os


UCI_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00502/online_retail_II.xlsx"
KAGGLE_URL = "https://www.kaggle.com/datasets/mashlyn/online-retail-ii-uci"
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def download_data(source="uci", dest_dir=DATA_DIR):
    """Загружает набор данных из выбранного источника и сохраняет в data/."""
    os.makedirs(dest_dir, exist_ok=True)

    if source == "uci":
        url = UCI_URL
        filename = os.path.join(dest_dir, "online_retail_II.xlsx")
    elif source == "kaggle":
        url = KAGGLE_URL
        filename = os.path.join(dest_dir, "retail_data.csv")
    else:
        raise ValueError(f"Неизвестный источник: {source}")

    # TODO: реализовать загрузку через requests/kaggle API
    print(f"Загрузка данных из {url}...")
    print(f"Сохранение в {filename}")
    return filename


def load_data(filepath=None):
    """Читает загруженный файл и возвращает данные."""
    if filepath is None:
        filepath = os.path.join(DATA_DIR, "online_retail_II.xlsx")

    # TODO: реализовать чтение через pandas
    print(f"Чтение данных из {filepath}...")
    return None


if __name__ == "__main__":
    path = download_data(source="uci")
    data = load_data(path)
    print("Загрузка завершена.")
