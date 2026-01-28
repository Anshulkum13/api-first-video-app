import certifi
import os
from flask import Flask
from flask_cors import CORS
import os
from dotenv import load_dotenv
from app.extensions import mongo, bcrypt, jwt # Import from our new file

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config["MONGO_URI"] = os.getenv("MONGO_URI")
    
    # Config
    app.config["MONGO_URI"] = os.getenv("MONGO_URI")
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
    
    # Initialize extensions with the app
    CORS(app)
    mongo.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)

    # Register Blueprints
    from app.routes.auth_routes import auth_bp
    from app.routes.video_routes import video_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(video_bp)

    return app