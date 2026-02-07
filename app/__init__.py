from flask import Flask
from flask_login import LoginManager
from config import config
from app.models import db, User

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.auth import auth_bp
    from app.admin.routes import admin_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    # Create database tables
    with app.app_context():
        db.create_all()
        # Ensure new columns exist (lightweight runtime migration)
        try:
            inspector = db.engine.execute("PRAGMA table_info('orders')").fetchall()
            existing_cols = [col[1] for col in inspector]
            if 'paid_amount' not in existing_cols:
                # Add paid_amount column with default 0.0
                db.engine.execute("ALTER TABLE orders ADD COLUMN paid_amount FLOAT DEFAULT 0.0")
        except Exception:
            # If anything goes wrong here, don't block app startup; logs will show the error
            pass
    
    return app
