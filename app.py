# app.py
from flask import Flask, render_template, request, redirect, url_for, session, flash
from src.core.config import Config
from src.services.club_service import ClubService
from src.services.auth_service import AuthService
from src.data.data_manager import DataManager

app = Flask(__name__, template_folder='src/ui', static_folder='assets')
app.config.from_object(Config)

club_service = ClubService()
auth_service = AuthService()

# --- ANA SAYFA ---
@app.route('/')
def index():
    clubs = club_service.get_all_clubs_as_objects()
    return render_template('index.html', clubs=clubs)

# --- KAYIT / GİRİŞ / ÇIKIŞ ---
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        success, msg = auth_service.register(request.form.get('username'), request.form.get('password'))
        flash(msg, "success" if success else "danger")
        if success: return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        success, msg = auth_service.login(request.form.get('username'), request.form.get('password'))
        if success:
            session['user'] = request.form.get('username')
            flash("Giriş yapıldı!", "success")
            return redirect(url_for('index'))
        flash(msg, "danger")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('index'))

# --- KULÜP DETAY ---
@app.route('/club/<name>')
def club_detail(name):
    clubs = club_service.get_all_clubs_as_objects()
    club = next((c for c in clubs if c._name == name), None)
    if club:
        return render_template('detail.html', club=club)
    flash("Kulüp bulunamadı.", "warning")
    return redirect(url_for('index'))

# --- YENİ PANEL OLUŞTURMA ---
@app.route('/create', methods=['GET', 'POST'])
def create_club():
    if 'user' not in session: return redirect(url_for('login'))
    if request.method == 'POST':
        all_data = DataManager.load_clubs()
        new_club = {
            "name": request.form.get('name'),
            "description": request.form.get('description'),
            "members": int(request.form.get('members')),
            "type": request.form.get('type'),
            "extra": request.form.get('extra'),
            "owner": session['user']
        }
        all_data.append(new_club)
        if DataManager.save_clubs(all_data):
            flash("Kulüp paneli oluşturuldu!", "success")
            return redirect(url_for('index'))
    return render_template('create.html')

# --- BİLGİLERİ GÜNCELLEME (EKSİK OLAN ROTA) ---
@app.route('/edit/<name>', methods=['GET', 'POST'])
def edit_club(name):
    if 'user' not in session: return redirect(url_for('login'))
    
    all_data = DataManager.load_clubs()
    club_item = next((c for c in all_data if c['name'] == name), None)
    
    # Yetki Kontrolü: Sadece sahibi düzenleyebilir
    if not club_item or club_item['owner'] != session['user']:
        flash("Bu kulübü düzenleme yetkiniz yok!", "danger")
        return redirect(url_for('index'))

    if request.method == 'POST':
        club_item['description'] = request.form.get('description')
        club_item['members'] = int(request.form.get('members'))
        if DataManager.save_clubs(all_data):
            flash("Bilgiler başarıyla güncellendi.", "success")
            return redirect(url_for('club_detail', name=name))
            
    return render_template('edit.html', club=club_item)

# --- KULÜBÜ SİLME ---
@app.route('/delete/<name>', methods=['POST'])
def delete_club(name):
    if 'user' not in session: return redirect(url_for('login'))
    all_data = DataManager.load_clubs()
    # Sadece sahibi silme işlemi yapabilir
    new_data = [c for c in all_data if not (c['name'] == name and c['owner'] == session['user'])]
    
    if len(new_data) < len(all_data):
        if DataManager.save_clubs(new_data):
            flash("Kulüp başarıyla silindi.", "info")
    else:
        flash("Silme yetkiniz yok!", "danger")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)