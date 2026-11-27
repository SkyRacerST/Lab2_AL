from .base import Dish

ALLOWED_STATUSES = ("new", "cooking", "served", "paid")


class Order:
    def __init__(self, table_number: int, status: str = "new"):
        self.table_number = table_number
        self.status = status
        self._dishes: list[Dish] = []

    # managed-атрибуты

    @property
    def table_number(self) -> int:
        return self._table_number

    @table_number.setter
    def table_number(self, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Номер столика должен быть целым положительным числом")
        self._table_number = value

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str) -> None:
        if value not in ALLOWED_STATUSES:
            raise ValueError(f"Статус должен быть одним из {ALLOWED_STATUSES}")
        self._status = value

    # работа с блюдами

    @property
    def dishes(self) -> list[Dish]:
        return list(self._dishes)

    def add_dish(self, dish: Dish) -> None:
        if not isinstance(dish, Dish):
            raise TypeError("Можно добавлять только объекты Dish")
        self._dishes.append(dish)

    def remove_dish(self, dish: Dish) -> None:
        self._dishes.remove(dish)

    # расчёты

    def calculate_subtotal(self) -> float:
        return round(sum(d.get_final_price() for d in self._dishes), 2)

    def calculate_discount(self) -> float:
        subtotal = self.calculate_subtotal()
        if subtotal > 2000:
            return round(subtotal * 0.10, 2)
        if subtotal > 1000:
            return round(subtotal * 0.05, 2)
        return 0.0

    def calculate_total(self) -> float:
        return round(self.calculate_subtotal() - self.calculate_discount(), 2)

    def estimated_wait_time(self) -> float:
        """Время ожидания = max(prep_time) + 5 мин буфер."""
        if not self._dishes:
            return 0.0
        return round(max(d.prep_time for d in self._dishes) + 5, 1)

    # dunder-методы

    def __str__(self) -> str:
        lines = [f"Заказ для столика №{self.table_number} (статус: {self.status})"]
        for d in self._dishes:
            lines.append(f"  • {d}")
        lines.append(f"  Подытог: {self.calculate_subtotal():.2f} руб.")
        lines.append(f"  Скидка:  {self.calculate_discount():.2f} руб.")
        lines.append(f"  ИТОГО:   {self.calculate_total():.2f} руб.")
        lines.append(f"  Ожидание: ~{self.estimated_wait_time():g} мин")
        return "\n".join(lines)

    def __repr__(self) -> str:
        return (
            f"Order(table_number={self.table_number!r}, "
            f"status={self.status!r}, dishes={len(self._dishes)})"
        )

    def __len__(self) -> int:
        return len(self._dishes)

    def __eq__(self, other) -> bool:
        if not isinstance(other, Order):
            return NotImplemented
        return (self.table_number, self.status) == (other.table_number, other.status)