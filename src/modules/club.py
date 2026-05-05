# src/modules/club.py

class Club:
    """Temel Kulüp Sınıfı (Encapsulation örneği)"""
    def __init__(self, name, description, member_count, owner):
        self._name = name  # Protected
        self._description = description
        self.__member_count = member_count  # Private (Encapsulation)
        self.owner = owner  # Yetkili kullanıcı adı

    def get_info(self):
        """Çok biçimlilik (Polymorphism) için temel metod"""
        return f"{self._name}: {self._description}"

    @property
    def member_count(self):
        """Getter (Encapsulation gereği)"""
        return self.__member_count

class AcademicClub(Club):
    """Kalıtım: Akademik Kulüp"""
    def __init__(self, name, description, member_count, owner, department):
        super().__init__(name, description, member_count, owner)
        self.department = department

    def get_info(self): # Polymorphism: Metod ezme
        return f"[Akademik - {self.department}] {self._name}: {self._description}"

class SocialClub(Club):
    """Kalıtım: Sosyal Kulüp"""
    def __init__(self, name, description, member_count, owner, activity_area):
        super().__init__(name, description, member_count, owner)
        self.activity_area = activity_area

    def get_info(self): # Polymorphism: Metod ezme
        return f"[Sosyal - {self.activity_area}] {self._name}: {self._description}"