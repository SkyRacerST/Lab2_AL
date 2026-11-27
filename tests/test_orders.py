import pytest
from restaurant import Appetizer, MainCourse, Dessert, Order


def test_order_add_dish_type_error():
    o = Order(table_number=1)
    with pytest.raises(TypeError):
        o.add_dish("not a dish")


def test_order_status_validation():
    o = Order(table_number=1)
    with pytest.raises(ValueError):
        o.status = "invalid"


def test_order_table_number_validation():
    with pytest.raises(ValueError):
        Order(table_number=0)


def test_order_empty_total():
    o = Order(table_number=1)
    assert o.calculate_total() == 0.0
    assert o.estimated_wait_time() == 0.0


def test_order_total_and_discount():
    o = Order(table_number=1)
    o.add_dish(MainCourse("Стейк", 1000, 20))  # 1100
    o.add_dish(Dessert("Тирамису", 200, 3))    # 210
    assert o.calculate_subtotal() == 1310.0
    assert o.calculate_discount() == 65.5       # 5%
    assert o.calculate_total() == 1244.5


def test_order_len_and_str():
    o = Order(table_number=1)
    o.add_dish(Appetizer("Салат", 100, 5))
    assert len(o) == 1
    assert "Заказ" in str(o)