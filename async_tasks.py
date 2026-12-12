import asyncio
import random
import time


# =========================================================
# Задача 1: Система обратного отсчёта для запуска ракеты
# =========================================================
async def check_engine() -> bool:
    print("Проверка двигателя...")
    await asyncio.sleep(1)
    print("Двигатель в норме.")
    return True


async def check_fuel() -> bool:
    print("Проверка уровня топлива...")
    await asyncio.sleep(1)
    print("Топливо в норме.")
    return True


async def check_navigation() -> bool:
    print("Проверка системы навигации...")
    await asyncio.sleep(1)
    print("Система навигации в норме.")
    return True


async def countdown(seconds: int) -> None:
    for current in range(seconds, 0, -1):
        print(f"До запуска: {current}...")
        await asyncio.sleep(1)
    print("Ракета запущена!")


async def launch_sequence(countdown_seconds: int = 5) -> None:
    print("--- ЗАДАЧА 1: Запуск ракеты ---")
    engine_ok = await check_engine()
    fuel_ok = await check_fuel()
    nav_ok = await check_navigation()

    if engine_ok and fuel_ok and nav_ok:
        print("Все проверки успешно завершены! Начинаем обратный отсчёт.")
        await countdown(countdown_seconds)
    else:
        print("Ошибка проверки систем. Запуск отменён.")


# =========================================================
# Задача 2: Система обработки заказов интернет-магазина
# =========================================================
async def check_product(order_id: int) -> None:
    print(f"[Заказ #{order_id}] Проверка наличия товара...")
    await asyncio.sleep(0.5)
    print(f"[Заказ #{order_id}] Товар в наличии.")


async def check_payment(order_id: int) -> None:
    print(f"[Заказ #{order_id}] Проверка оплаты...")
    await asyncio.sleep(0.5)
    print(f"[Заказ #{order_id}] Оплата подтверждена.")


async def create_delivery(order_id: int) -> None:
    print(f"[Заказ #{order_id}] Оформление доставки...")
    await asyncio.sleep(0.5)
    print(f"[Заказ #{order_id}] Доставка создана.")


async def process_order(order_id: int) -> None:
    await check_product(order_id)
    await check_payment(order_id)
    await create_delivery(order_id)
    print(f"[Заказ #{order_id}] Заказ полностью обработан!\n")


async def run_shop_orders() -> None:
    print("\n--- ЗАДАЧА 2: Обработка заказов интернет-магазина ---")
    orders = [101, 102, 103]
    for order_id in orders:
        await process_order(order_id)


# =========================================================
# Задача 3: Система приготовления заказов в большом кафе
# =========================================================
async def prepare_coffee(order_id: int, prep_time: float) -> str:
    await asyncio.sleep(prep_time)
    return f"Заказ #{order_id}: Кофе готов (за {prep_time} сек.)"


async def prepare_tea(order_id: int, prep_time: float) -> str:
    await asyncio.sleep(prep_time)
    return f"Заказ #{order_id}: Чай готов (за {prep_time} сек.)"


async def prepare_dessert(order_id: int, prep_time: float) -> str:
    await asyncio.sleep(prep_time)
    return f"Заказ #{order_id}: Десерт готов (за {prep_time} сек.)"


async def run_cafe() -> None:
    print("--- ЗАДАЧА 3: Приготовление заказов в кафе ---")
    start_time = time.perf_counter()

    coffee_task = asyncio.create_task(prepare_coffee(1, 2.0))
    tea_task = asyncio.create_task(prepare_tea(1, 1.5))
    dessert_task = asyncio.create_task(prepare_dessert(1, 3.0))

    print("Официант обслуживает других клиентов")

    results = await asyncio.gather(coffee_task, tea_task, dessert_task)
    for res in results:
        print(res)

    elapsed = time.perf_counter() - start_time
    print(f"Общее время выполнения: {elapsed:.2f} сек.\n")


# =========================================================
# Задача 4: Система одновременной проверки банковских карт
# =========================================================
async def verify_card(card_number: str, owner_name: str) -> dict:
    await asyncio.sleep(random.uniform(0.2, 0.8))
    # Простая проверка для тестовых данных: 16 цифр без пробелов и не оканчивается на '0'
    digits = card_number.replace(" ", "")
    is_valid = len(digits) == 16 and digits.isdigit() and not digits.endswith("0")
    return {
        "card_number": card_number,
        "owner": owner_name,
        "valid": is_valid,
    }


async def run_card_verification() -> None:
    print("--- ЗАДАЧА 4: Одновременная проверка 20 банковских карт ---")
    test_cards = [
        ("4000 1234 5678 9011", "Алексей Смирнов"),
        ("4000 1234 5678 9012", "Мария Иванова"),
        ("4000 1234 5678 9010", "Дмитрий Козлов"),
        ("5100 9876 5432 1001", "Елена Попова"),
        ("5100 9876 5432 1002", "Сергей Соколов"),
        ("5100 9876 5432 1000", "Анна Лебедева"),
        ("2200 1111 2222 3331", "Игорь Новиков"),
        ("2200 1111 2222 3332", "Ольга Морозова"),
        ("2200 1111 2222 3330", "Павел Петров"),
        ("4111 2222 3333 4441", "Наталья Волкова"),
        ("4111 2222 3333 4442", "Артём Соловьёв"),
        ("4111 2222 3333 4443", "Татьяна Васильева"),
        ("5555 6666 7777 8881", "Максим Зайцев"),
        ("5555 6666 7777 8880", "Юлия Павлова"),
        ("2202 3333 4444 5551", "Никита Семёнов"),
        ("2202 3333 4444 5552", "Виктория Голубева"),
        ("4276 8888 9999 1111", "Роман Виноградов"),
        ("4276 8888 9999 1110", "Дарья Богданова"),
        ("5469 7777 1111 2221", "Кирилл Воробьёв"),
        ("5469 7777 1111 2222", "Екатерина Фёдорова"),
    ]

    tasks = [verify_card(number, owner) for number, owner in test_cards]
    results = await asyncio.gather(*tasks)

    valid_cards = [r for r in results if r["valid"]]
    invalid_cards = [r for r in results if not r["valid"]]

    print("Действительные карты:")
    for card in valid_cards:
        print(f"  + {card['card_number']} ({card['owner']})")

    print("\nНедействительные карты:")
    for card in invalid_cards:
        print(f"  - {card['card_number']} ({card['owner']})")

    print(f"\nКоличество успешно проверенных карт: {len(valid_cards)} из {len(results)}")


async def main() -> None:
    await launch_sequence(5)
    await run_shop_orders()
    await run_cafe()
    await run_card_verification()


if __name__ == "__main__":
    asyncio.run(main())
