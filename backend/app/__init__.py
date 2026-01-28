from flask import Flask
from flask_cors import CORS
from .extensions import mongo
from config import Config # Import our new config

def create_app():
    app = Flask(__name__)
    
    # Apply settings from the Config class
    app.config.from_object(Config)
    
    mongo.init_app(app)
    
    from .routes.auth_routes import auth_bp
    from .routes.video_routes import video_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(video_bp, url_prefix='/video')
    
    return app