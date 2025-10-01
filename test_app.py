"""Тестовый скрипт для проверки работы приложения"""
import api_client
import storage

# Тест 1: Получение данных от API
print("=== Тест 1: Получение данных от API ===")
rates_data = api_client.get_currency_rates("USD")
if rates_data:
    print(f"✅ Данные получены успешно!")
    print(f"Базовая валюта: {rates_data.get('base_code')}")
    print(f"Количество валют: {len(rates_data.get('rates', {}))}")
    print(f"Примеры курсов:")
    for currency in ["RUB", "EUR", "GBP"]:
        rate = rates_data.get("rates", {}).get(currency)
        if rate:
            print(f"  1 USD = {rate} {currency}")
else:
    print("❌ Ошибка получения данных")

# Тест 2: Сохранение в кэш
print("\n=== Тест 2: Сохранение в кэш ===")
if rates_data:
    storage.save_to_file(rates_data)
    print("✅ Данные сохранены в currency_rates.json")

# Тест 3: Чтение из кэша
print("\n=== Тест 3: Чтение из кэша ===")
cached_data = storage.read_from_file()
if cached_data:
    print("✅ Данные успешно прочитаны из кэша")
    print(f"Базовая валюта из кэша: {cached_data.get('base_code')}")
else:
    print("❌ Ошибка чтения кэша")

# Тест 4: Конвертация
print("\n=== Тест 4: Конвертация валют ===")
if rates_data and "rates" in rates_data:
    rates = rates_data["rates"]
    amount = 100
    from_curr = "USD"
    to_curr = "RUB"
    
    from_rate = rates.get(from_curr, 1.0 if from_curr == "USD" else None)
    to_rate = rates.get(to_curr)
    
    if from_rate and to_rate:
        result = (amount / from_rate) * to_rate
        print(f"✅ {amount} {from_curr} = {result:.2f} {to_curr}")
    else:
        print("❌ Ошибка конвертации")

print("\n=== Все тесты завершены ===")

