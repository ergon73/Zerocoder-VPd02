import json
import os
import time

# Имя файла для кэша
CACHE_FILE = "currency_rates.json"
# Время жизни кэша в секундах (24 часа)
CACHE_DURATION = 24 * 60 * 60

def save_to_file(data: dict):
    """
    Сохраняет данные в JSON-файл.
    """
    try:
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    except IOError as e:
        print(f"Ошибка при записи в файл: {e}")

def read_from_file() -> dict | None:
    """
    Читает данные из JSON-файла, если он существует и не устарел.
    """
    if not os.path.exists(CACHE_FILE):
        return None

    try:
        # Проверяем, что файл не старше 24 часов
        if os.path.getmtime(CACHE_FILE) < time.time() - CACHE_DURATION:
            print("Кэш устарел. Будут запрошены новые данные.")
            return None

        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError) as e:
        print(f"Ошибка при чтении файла кэша: {e}")
        return None