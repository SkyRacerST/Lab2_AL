from abc import ABC, abstractmethod

class Dish(ABC):
    def __init__(self, name: str, price: float, prep_time: float):
        self.name = name
        self.price = price
        self.prep_time = prep_time

    # managed-атрибуты

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название блюда должно быть непустой строкой")
        self._name = value.strip()

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError("Цена должна быть числом")
        if value < 0:
            raise ValueError("Цена не может быть отрицательной")
        self._price = float(value)

    @property
    def prep_time(self) -> float:
        return self._prep_time

    @prep_time.setter
    def prep_time(self, value: float) -> None:
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError("Время приготовления должно быть числом")
        if value < 0:
            raise ValueError("Время приготовления не может быть отрицательным")
        self._prep_time = float(value)

    # абстрактные методы

    @abstractmethod
    def get_final_price(self) -> float:
        """Итоговая цена блюда (с учётом наценок наследника)."""
        raise NotImplementedError

    @abstractmethod
    def get_description(self) -> str:
        """Текстовое описание блюда."""
        raise NotImplementedError

    # dunder-методы

    def __str__(self) -> str:
        return f"{self.name} — {self.price:.2f} руб. ({self.prep_time:g} мин)"

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(name={self.name!r}, "
            f"price={self.price!r}, prep_time={self.prep_time!r})"
        )

    def __eq__(self, other) -> bool:
        if not isinstance(other, Dish):
            return NotImplemented
        return (self.name, self.price) == (other.name, other.price)

    def __lt__(self, other) -> bool:
        if not isinstance(other, Dish):
            return NotImplemented
        return self.price < other.price