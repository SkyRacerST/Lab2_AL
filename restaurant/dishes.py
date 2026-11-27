from .base import Dish


class Appetizer(Dish):
    # Закуска. Наценка 0% (базовая цена).

    def get_final_price(self) -> float:
        return round(self.price, 2)

    def get_description(self) -> str:
        return f"Закуска «{self.name}», {self.prep_time:g} мин"

    def __str__(self) -> str:
        return f"[Закуска] {super().__str__()}"


class MainCourse(Dish):
    # Основное блюдо. Наценка 10% за сложность приготовления.

    MARKUP = 0.10

    def get_final_price(self) -> float:
        return round(self.price * (1 + self.MARKUP), 2)

    def get_description(self) -> str:
        return f"Основное блюдо «{self.name}», {self.prep_time:g} мин"

    def __str__(self) -> str:
        return f"[Основное] {super().__str__()} (+10%)"


class Dessert(Dish):
    # Десерт. Наценка 5%.

    MARKUP = 0.05

    def get_final_price(self) -> float:
        return round(self.price * (1 + self.MARKUP), 2)

    def get_description(self) -> str:
        return f"Десерт «{self.name}», {self.prep_time:g} мин"

    def __str__(self) -> str:
        return f"[Десерт] {super().__str__()} (+5%)"