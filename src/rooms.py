from data.db import hotel, nid
from src.users import role

def add_room(number, price):
    """
     Додаваня нового номера
    """
    if role() != "manager":
        return "Тільки менеджер"
    r = {"id": nid("room"), "number": number, "price": price, "status": "вільний"}
    hotel["rooms"].append(r)
    return r

def show_rooms():
    """
    Показати всі номери
    """
    return hotel["rooms"]