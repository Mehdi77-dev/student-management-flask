from datetime import datetime, timedelta
from flask import render_template, Blueprint
from Model.etudiant import Etudiant
from Model.professeur import Professeur
from Model.matiere import Matiere
from Model.note import Note

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def dashboard():
    # Calcul des statistiques
    total_etudiants = Etudiant.query.count()
    total_professeurs = Professeur.query.count()
    
    # Get statistics from models
    total_matieres = Matiere.query.count()
    total_notes = Note.query.count()
    
    # Calcul des changements ce mois-ci
    last_month = datetime.now() - timedelta(days=30)
    
    etudiants_last_month = Etudiant.query.filter(
        Etudiant.date_inscription >= last_month
    ).count()
    etudiants_change = round(etudiants_last_month / (total_etudiants - etudiants_last_month)) * 100 if total_etudiants > etudiants_last_month else 0
    
    professeurs_last_month = Professeur.query.filter(
        Professeur.Date_embauche >= last_month
    ).count()
    professeurs_change = round(professeurs_last_month / (total_professeurs - professeurs_last_month)) * 100 if total_professeurs > professeurs_last_month else 0
    
    # Récupération des derniers étudiants
    derniers_etudiants = Etudiant.query.order_by(
        Etudiant.date_inscription.desc()
    ).limit(5).all()
    
    # Récupération des derniers professeurs
    derniers_professeurs = Professeur.query.order_by(
        Professeur.Date_embauche.desc()
    ).limit(5).all()
    
    return render_template('dashboard/index.html', 
        stats={
            'total_etudiants': total_etudiants,
            'total_professeurs': total_professeurs,
            'total_matieres': total_matieres,
            'total_notes': total_notes,
            'etudiants_change': etudiants_change,
            'professeurs_change': professeurs_change,
            'nouvelles_matieres': 0,
            'nouvelles_notes': 0
        },
        derniers_etudiants=derniers_etudiants,
        derniers_professeurs=derniers_professeurs
    )