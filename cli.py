import api_client
import storage
import sys
import os

# Настройка кодировки UTF-8 для Windows
if sys.platform == "win32":
    # Устанавливаем UTF-8 для вывода в консоль
    if sys.stdout.encoding != 'utf-8':
        sys.stdout.reconfigure(encoding='utf-8')
    if sys.stderr.encoding != 'utf-8':
        sys.stderr.reconfigure(encoding='utf-8')
    # Устанавливаем кодовую страницу 65001 (UTF-8) для Windows консоли
    os.system('chcp 65001 > nul')

def display_rates(rates: dict, base_currency: str):
    """
    Выводит курсы для заданных валют.
    """
    currencies_to_show = ["RUB", "EUR", "GBP"]
    print(f"\nКурсы для базовой валюты {base_currency}:")
    for currency in currencies_to_show:
        if currency in rates:
            print(f"  1 {base_currency} = {rates[currency]} {currency}")
        else:
            print(f"  Курс для {currency} не найден.")

def convert_currency(rates_data: dict):
    """
    Конвертирует сумму из одной валюты в другую.
    """
    print("\n--- Конвертер валют ---")
    conversion_rates = rates_data.get("rates", {})
    base_currency = rates_data.get("base_code", "USD")
    
    # Добавляем базовую валюту в список доступных, если её там нет
    available_currencies = list(conversion_rates.keys())
    if base_currency not in available_currencies:
        available_currencies.append(base_currency)
    
    from_currency = input("Из какой валюты конвертировать (например, USD): ").upper()
    if from_currency not in available_currencies:
        print(f"Ошибка: Неверный код исходной валюты '{from_currency}'.")
        print(f"Доступные валюты: {', '.join(sorted(available_currencies)[:10])}...")
        return

    to_currency = input("В какую валюту конвертировать (например, RUB): ").upper()
    if to_currency not in available_currencies:
        print(f"Ошибка: Неверный код целевой валюты '{to_currency}'.")
        print(f"Доступные валюты: {', '.join(sorted(available_currencies)[:10])}...")
        return
        
    try:
        amount = float(input("Введите сумму для конвертации: "))
        if amount < 0:
            print("Ошибка: Сумма не может быть отрицательной.")
            return
    except ValueError:
        print("Ошибка: Сумма должна быть числом.")
        return

    # Получаем курсы валют (базовая валюта имеет курс 1.0)
    from_rate = conversion_rates.get(from_currency, 1.0 if from_currency == base_currency else None)
    to_rate = conversion_rates.get(to_currency, 1.0 if to_currency == base_currency else None)
    
    if from_rate is None or to_rate is None:
        print("Ошибка: Не удалось получить курсы валют для конвертации.")
        return
    
    # Сначала переводим в базовую валюту, затем в целевую
    result = (amount / from_rate) * to_rate
    
    print(f"\nРезультат: {amount} {from_currency} = {result:.4f} {to_currency}")


def main():
    """
    Главная функция приложения.
    """
    base_currency = input("Введите базовую валюту (например, USD): ").upper().strip()
    
    # Валидация кода валюты (должен быть 3-буквенным и содержать только буквы)
    if len(base_currency) != 3 or not base_currency.isalpha():
        print(f"Ошибка: '{base_currency}' не является корректным кодом валюты.")
        print("Код валюты должен состоять из 3 букв (например, USD, EUR, RUB).")
        return
    
    # Пытаемся прочитать данные из кэша
    rates_data = storage.read_from_file()

    # Если в кэше пусто или он для другой валюты - запрашиваем новые
    if not rates_data or rates_data.get("base_code") != base_currency:
        print(f"Запрашиваем свежие курсы валют для {base_currency}...")
        rates_data = api_client.get_currency_rates(base_currency)
        if rates_data:
            # Проверяем, что API вернул корректные данные
            if rates_data.get("result") == "error":
                print(f"Ошибка API: {rates_data.get('error-type', 'Неизвестная ошибка')}")
                print(f"Возможно, код валюты '{base_currency}' не поддерживается.")
                return
            storage.save_to_file(rates_data)
            print("Данные успешно получены и сохранены в кэш.")
        else:
            print(f"Не удалось получить данные о курсах для '{base_currency}'.")
            return
    else:
        print(f"Используем кэшированные данные для {base_currency}.")

    if not rates_data or "rates" not in rates_data:
        print("Ошибка: Некорректные данные о курсах. Завершение работы.")
        return
        
    while True:
        print("\n--- Меню ---")
        print("1. Показать курсы для RUB, EUR, GBP")
        print("2. Конвертировать сумму")
        print("0. Выход")
        
        choice = input("Выберите действие: ")
        
        if choice == '1':
            display_rates(rates_data["rates"], base_currency)
        elif choice == '2':
            convert_currency(rates_data)
        elif choice == '0':
            print("До свидания!")
            break
        else:
            print("Неверный выбор, попробуйте снова.")


if __name__ == "__main__":
    main()