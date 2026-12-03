from flask import Flask, render_template, redirect, url_for
from extensions import db
from Config import Config
from flask_migrate import Migrate
import os
from flask_login import LoginManager

login_manager = LoginManager()

@login_manager.user_loader
def load_user(user_id):
    from Model.user import User  # Import here to avoid circular dependencies
    return User.query.get(int(user_id))

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize login_manager with the app
    login_manager.init_app(app)
    
    # Initialize extensions
    db.init_app(app)
    migrate = Migrate()          
    migrate.init_app(app, db)
    
    # Import models
    with app.app_context():
        from Model import etudiant, professeur, matiere, note, bulletin, importation, user
    
    # Register blueprints
    register_blueprints(app)
    
    # Register base routes
    register_routes(app)
    
    return app

def register_blueprints(app):
    from controller.etudiant_controller import etudiant_bp
    app.register_blueprint(etudiant_bp, url_prefix='/etudiant')
    from controller.professeur_controller import professeur_bp
    app.register_blueprint(professeur_bp, url_prefix='/professeur')
    from controller.import_controller import import_bp
    app.register_blueprint(import_bp, url_prefix='/import')
    from controller.matiere_controller import matiere_bp
    app.register_blueprint(matiere_bp, url_prefix='/matiere')
    from controller.dashboard_controller import dashboard_bp
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')
    from controller.user_controller import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    from controller.note_controller import note_bp
    app.register_blueprint(note_bp, url_prefix='/note')

def register_routes(app):
    @app.route('/')
    def home():
        return redirect(url_for('dashboard.dashboard'))



    # Notes routes
    @app.route('/note')
    def note():
        return render_template('notes/note.html')

    @app.route('/ajouter_note')
    def ajouter_note():
        return render_template('notes/ajouter_note.html')

    @app.route('/afficher_note')
    def afficher_note():
        return render_template('notes/afficher_note.html')

    @app.route('/modifier_note')
    def modifier_note():
        return render_template('notes/modifier_note.html')


    # Other routes
    @app.route('/calendrier')
    def calendrier():
        return render_template('calendrier/calendrier.html')

    @app.route('/deconnexion')
    def deconnexion():
        return redirect(url_for('auth.login'))

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)