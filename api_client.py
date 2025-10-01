import requests

# Константа с URL для API
API_URL = "https://open.er-api.com/v6/latest/{base}"

def get_currency_rates(base_currency: str) -> dict:
    """
    Получает курсы валют с API для указанной базовой валюты.

    Args:
        base_currency: Трёхбуквенный код базовой валюты (например, "USD").

    Returns:
        Словарь с данными о курсах или None в случае ошибки.
    """
    url = API_URL.format(base=base_currency)
    try:
        response = requests.get(url, timeout=10)
        # Проверка на успешный статус ответа (200 OK)
        if response.status_code != 200:
            print(f"Ошибка: Не удалось получить данные. Статус-код: {response.status_code}")
            return None
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: {e}")
        return None