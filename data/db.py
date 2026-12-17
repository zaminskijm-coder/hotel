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

def nid(kind: str) -> int:
    """
    Створення нового номера для списку
    """
    return len(hotel[kind + "s"]) + 1

