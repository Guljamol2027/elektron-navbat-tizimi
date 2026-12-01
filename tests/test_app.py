import pytest
from app import valid_ticket, next_ticket, oldindagilar


@pytest.mark.parametrize("raqam, kutilgan", [
    ("A-015", True), ("B-001", True), ("C-999", True),
    ("A-000", False), ("a-015", False), ("A-15", False),
    ("AB-015", False), ("A015", False), (15, False), (None, False),
])
def test_valid_ticket(raqam, kutilgan):
    assert valid_ticket(raqam) is kutilgan


def test_next_ticket_oddiy():
    assert next_ticket("A", 0) == "A-001"
    assert next_ticket("B", 14) == "B-015"


def test_next_ticket_chegara():
    assert next_ticket("C", 998) == "C-999"
    with pytest.raises(OverflowError):
        next_ticket("C", 999)


@pytest.mark.parametrize("bolim, oxirgi", [("a", 1), ("AB", 1), ("", 1), ("A", -1), ("A", True), ("A", "5")])
def test_next_ticket_xato_kirish(bolim, oxirgi):
    with pytest.raises(ValueError):
        next_ticket(bolim, oxirgi)


def test_oldindagilar():
    navbat = ["A-012", "A-013", "A-014", "A-015"]
    assert oldindagilar(navbat, "A-012") == 0
    assert oldindagilar(navbat, "A-015") == 3
    with pytest.raises(ValueError):
        oldindagilar(navbat, "A-020")
