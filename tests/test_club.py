# tests/test_club.py
import sys
import os

# Projenin kök dizinini Python yoluna ekle (Böylece src klasörünü bulabilir)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.modules.club import AcademicClub, SocialClub

def test_club_logic():
    print("--- OOP Mantık Testleri Başlatılıyor ---")

    try:
        # 1. Akademik Kulüp Testi (Kalıtım ve Parametre Kontrolü)
        # Parametre sırası: name, description, member_count, owner, department
        bilim_kulubu = AcademicClub(
            "Yapay Zeka", 
            "Geleceğin teknolojilerini inceler.", 
            42, 
            "admin_user", 
            "Bilgisayar Mühendisliği"
        )
        
        # 2. Sosyal Kulüp Testi
        # Parametre sırası: name, description, member_count, owner, activity_area
        muzik_kulubu = SocialClub(
            "Rock Topluluğu", 
            "Konserler ve provalar düzenler.", 
            25, 
            "ali_yilmaz", 
            "Müzik ve Sanat"
        )

        # 3. Encapsulation (Kapsülleme) Testi
        # Private değişkene (@property sayesinde) erişebiliyor muyuz?
        assert bilim_kulubu.member_count == 42
        print("[BAŞARILI] Kapsülleme (Encapsulation) çalışıyor.")

        # 4. Polymorphism (Çok Biçimlilik) Testi
        # Her sınıf kendi get_info() metodunu düzgün çalıştırıyor mu?
        info_academic = bilim_kulubu.get_info()
        info_social = muzik_kulubu.get_info()

        assert "[Akademik" in info_academic
        assert "[Sosyal" in info_social
        print("[BAŞARILI] Çok Biçimlilik (Polymorphism) çalışıyor.")

        # 5. Yetkilendirme (Owner) Testi
        assert muzik_kulubu.owner == "ali_yilmaz"
        print("[BAŞARILI] Sahiplik (Owner) bilgisi aktarımı doğru.")

        print("\n>>> TÜM TESTLER BAŞARIYLA TAMAMLANDI! <<<")

    except AssertionError as e:
        print(f"[HATA] Testlerden biri başarısız oldu: {e}")
    except Exception as e:
        print(f"[HATA] Beklenmedik bir hata oluştu: {e}")

if __name__ == "__main__":
    test_club_logic()