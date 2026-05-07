# src/utils/helpers.py

def format_club_name(name):
    """Kulüp isimlerini standart hale getirmek için kullanılır."""
    return name.strip().title()

def validate_member_count(count):
    """Üye sayısının negatif olmadığını kontrol eder."""
    return max(0, count)