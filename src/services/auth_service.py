# src/services/auth_service.py
import json
import os
from src.modules.user import User

class AuthService:
    def __init__(self):
        self.file_path = os.path.join('data', 'data', 'users.json')

    def _load_users(self):
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def register(self, username, password):
        users = self._load_users()
        # Kullanıcı adı kontrolü
        if any(u['username'] == username for u in users):
            return False, "Bu kullanıcı adı zaten alınmış."
        
        users.append({"username": username, "password": password})
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(users, f, ensure_ascii=False, indent=4)
        return True, "Kayıt başarılı!"

    def login(self, username, password):
        users = self._load_users()
        for u in users:
            if u['username'] == username and u['password'] == password:
                return True, "Giriş başarılı!"
        return False, "Kullanıcı adı veya şifre hatalı."