hotel = {

    "rooms":  [],
    "clients": [],
    "reservations": [],
    "checks": [],
    "user":{},
}
USERS = {
    "reception": ("123", "receptionist"),
    "manager":   ("456", "manager"),
}


def nid(kind):
    """
    Створення нового номера для списку
    """
    return len(hotel[kind + "s"]) + 1


def find(items, i):
    """
    Пошук елемента за номером
    """
    for x in items:
        if x["id"] == i:
            return x
    return "Не знайдено"
