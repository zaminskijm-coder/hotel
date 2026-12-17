from data.db import hotel, USERS

def login(name: str, pwd: str):
    """
    Увійти в систему
    """
    for user in USERS:
        if user == name and USERS[user][0] == pwd:
            hotel["user"] = {"name": name, "role": USERS[user][1]}
            return hotel["user"]
    return "Невірний логін або пароль"
def logout():
    """
    Вихід з акаунта
    """
    hotel["user"] = {}
    return "Вихід виконано"



def role():
    """
     роль поточного користувача
    """
    if hotel["user"]:
        return hotel["user"]["role"]
    return "гість"