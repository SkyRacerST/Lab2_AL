import pytest
from restaurant import Appetizer, MainCourse, Dessert


def test_dish_price_negative_raises():
    with pytest.raises(ValueError):
        Appetizer("Салат", -10, 5)


def test_dish_name_empty_raises():
    with pytest.raises(ValueError):
        Appetizer("", 100, 5)


def test_appetizer_final_price():
    d = Appetizer("Салат", 100, 5)
    assert d.get_final_price() == 100


def test_maincourse_markup():
    d = MainCourse("Стейк", 1000, 20)
    assert d.get_final_price() == 1100


def test_dessert_markup():
    d = Dessert("Тирамису", 200, 3)
    assert d.get_final_price() == 210


def test_dunder_str_and_repr():
    d = Appetizer("Салат", 100, 5)
    assert "Салат" in str(d)
    assert "Appetizer" in repr(d)


def test_dunder_eq_and_lt():
    a = Appetizer("Салат", 100, 5)
    b = Appetizer("Салат", 100, 5)
    c = Appetizer("Суп", 300, 10)
    assert a == b
    assert a < c