from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_equipo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'clave_secreta_equipo_2026'

    db.init_app(app)
    migrate.init_app(app, db)

    from blueprintapp.core.routes import bp_core
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.tareas.routes import bp_tarea
    
    app.register_blueprint(bp_core)
    
    app.register_blueprint(bp_miembro, url_prefix='/miembros')
    app.register_blueprint(bp_tarea, url_prefix='/tareas')

    return app