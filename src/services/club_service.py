# src/services/club_service.py
from src.modules.club import AcademicClub, SocialClub
from src.data.data_manager import DataManager

class ClubService:
    def get_all_clubs_as_objects(self):
        raw_data = DataManager.load_clubs()
        club_objects = []
        
        for item in raw_data:
            # Parametre sırası: name, description, members, owner, extra
            owner_info = item.get('owner', 'Bilinmiyor')
            if item['type'] == 'Akademik':
                obj = AcademicClub(item['name'], item['description'], item['members'], owner_info, item['extra'])
            else:
                obj = SocialClub(item['name'], item['description'], item['members'], owner_info, item['extra'])
            club_objects.append(obj)
            
        return club_objects