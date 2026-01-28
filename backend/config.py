import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # We use a fallback here. If the .env is broken or wrong, 
    # it DEFAULTS to local, ensuring the app never breaks.
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://127.0.0.1:27017/video_app")
    JWT_SECRET = os.getenv("JWT_SECRET", "super-secret-key")