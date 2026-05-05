# src/data/data_manager.py
import json, os

class DataManager:
    @staticmethod
    def load_clubs():
        try:
            path = os.path.join('data', 'data', 'kulupler.json')
            if not os.path.exists(path): return []
            with open(path, 'r', encoding='utf-8') as f: return json.load(f)
        except: return []

    @staticmethod
    def save_clubs(data):
        try:
            path = os.path.join('data', 'data', 'kulupler.json')
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            return True
        except: return False