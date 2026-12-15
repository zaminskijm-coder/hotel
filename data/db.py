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
    Створеня нового номера
    """
    return len(hotel[kind + "s"]) + 1

