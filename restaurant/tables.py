class Table:
    def __init__(self, number: int, capacity: int):
        self.number = number
        self.capacity = capacity
        self._is_occupied = False

    # managed-атрибуты

    @property
    def number(self) -> int:
        return self._number

    @number.setter
    def number(self, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Номер столика должен быть целым положительным")
        self._number = value

    @property
    def capacity(self) -> int:
        return self._capacity

    @capacity.setter
    def capacity(self, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Вместимость должна быть целым положительным")
        self._capacity = value

    @property
    def is_occupied(self) -> bool:
        return self._is_occupied

    # методы

    def occupy(self) -> None:
        if self._is_occupied:
            raise RuntimeError(f"Столик №{self.number} уже занят")
        self._is_occupied = True

    def free(self) -> None:
        if not self._is_occupied:
            raise RuntimeError(f"Столик №{self.number} и так свободен")
        self._is_occupied = False

    # dunder-методы

    def __str__(self) -> str:
        state = "занят" if self._is_occupied else "свободен"
        return f"Столик №{self.number} (мест: {self.capacity}, {state})"

    def __repr__(self) -> str:
        return (
            f"Table(number={self.number!r}, capacity={self.capacity!r}, "
            f"is_occupied={self._is_occupied!r})"
        )

    def __eq__(self, other) -> bool:
        if not isinstance(other, Table):
            return NotImplemented
        return (self.number, self.capacity) == (other.number, other.capacity)

    def __lt__(self, other) -> bool:
        if not isinstance(other, Table):
            return NotImplemented
        return self.number < other.number