"""CLI-интерфейс приложения «Ресторан MVP»."""

from restaurant import Appetizer, MainCourse, Dessert, Order, Table
from reports import export_docx, export_xlsx
from database import init_db, save_calculation, fetch_history


DISH_TYPES = {
    "1": ("Закуска", Appetizer),
    "2": ("Основное блюдо", MainCourse),
    "3": ("Десерт", Dessert),
}

TABLES = [Table(1, 2), Table(2, 4), Table(3, 6)]


def print_menu() -> None:
    print("\n=== РЕСТОРАН MVP ===")
    print("1. Создать заказ и добавить блюда")
    print("2. Показать все столики")
    print("3. Сохранить последний чек в .docx")
    print("4. Сохранить последний чек в .xlsx")
    print("5. Показать историю из БД")
    print("0. Выход")


def ask_dish() -> "object":
    print("Тип блюда:")
    for key, (label, _) in DISH_TYPES.items():
        print(f"  {key}. {label}")
    choice = input("Выбор: ").strip()
    if choice not in DISH_TYPES:
        raise ValueError("Неверный тип блюда")
    label, cls = DISH_TYPES[choice]
    name = input("Название: ").strip()
    price = float(input("Цена (руб.): "))
    prep = float(input("Время приготовления (мин): "))
    return cls(name, price, prep)


def create_order() -> Order | None:
    print("\nДоступные столики:")
    for t in TABLES:
        print(f"  {t}")
    try:
        num = int(input("Номер столика: "))
    except ValueError:
        print("Ошибка: номер столика должен быть числом")
        return None

    table = next((t for t in TABLES if t.number == num), None)
    if table is None:
        print("Ошибка: столик не найден")
        return None
    if table.is_occupied:
        print(f"Ошибка: столик №{num} занят")
        return None

    order = Order(table_number=num)
    while True:
        try:
            dish = ask_dish()
            order.add_dish(dish)
        except (ValueError, TypeError) as e:
            print(f"Ошибка: {e}")
            continue
        more = input("Добавить ещё блюдо? (y/n): ").strip().lower()
        if more != "y":
            break

    if len(order) == 0:
        print("Заказ пуст, отмена")
        return None

    table.occupy()
    order.status = "cooking"
    print("\n" + str(order))
    return order


def main() -> None:
    init_db()
    last_order: Order | None = None

    while True:
        print_menu()
        choice = input("Выбор: ").strip()
        if choice == "0":
            print("До свидания!")
            break
        elif choice == "1":
            last_order = create_order()
            if last_order:
                save_calculation(last_order)
        elif choice == "2":
            for t in TABLES:
                print(f"  {t}")
        elif choice == "3":
            if last_order is None:
                print("Нет последнего заказа")
            else:
                path = export_docx(last_order)
                print(f"Сохранено: {path}")
        elif choice == "4":
            if last_order is None:
                print("Нет последнего заказа")
            else:
                path = export_xlsx(last_order)
                print(f"Сохранено: {path}")
        elif choice == "5":
            rows = fetch_history()
            if not rows:
                print("История пуста")
            for r in rows:
                print(f"  #{r[0]} | {r[1]} | итого={r[3]:.2f} руб. | {r[4]:g} мин")
        else:
            print("Неверный пункт меню")


if __name__ == "__main__":
    main()