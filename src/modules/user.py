# src/modules/user.py

class User:
    def __init__(self, username, password, role="student"):
        self.username = username
        self.__password = password  # Private: Kapsülleme örneği
        self.role = role

    def check_password(self, password):
        return self.__password == password

    # Getter/Setter (Encapsulation gereği)
    @property
    def password(self):
        return "********" # Şifreyi asla açık dönme