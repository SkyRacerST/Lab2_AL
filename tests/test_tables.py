import pytest
from restaurant import Table


def test_table_capacity_validation():
    with pytest.raises(ValueError):
        Table(number=1, capacity=0)


def test_table_occupy_free():
    t = Table(1, 4)
    assert t.is_occupied is False
    t.occupy()
    assert t.is_occupied is True
    t.free()
    assert t.is_occupied is False


def test_table_double_occupy_raises():
    t = Table(1, 4)
    t.occupy()
    with pytest.raises(RuntimeError):
        t.occupy()


def test_table_str_and_repr():
    t = Table(3, 6)
    assert "Столик №3" in str(t)
    assert "Table" in repr(t)