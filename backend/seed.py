import bcrypt
from pymongo import MongoClient

# Local MongoDB connection
client = MongoClient("mongodb://127.0.0.1:27017/")
db = client.video_app

def seed_db():
    db.users.delete_many({})
    db.videos.delete_many({})

    # Hash password for security requirement
    hashed_pw = bcrypt.hashpw("password123".encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    db.users.insert_one({
        "name": "Anshul Kumar",
        "email": "test@test.com",
        "password": hashed_pw
    })

    db.videos.insert_many([
        {
            "title": "Introduction to API-First",
            "description": "Why thin clients are the future of mobile dev.",
            "youtube_id": "dQw4w9WgXcQ",
            "thumbnail_url": "https://img.youtube.com/vi/dQw4w9WgXcQ/0.jpg",
            "is_active": True
        },
        {
            "title": "Flask + React Native",
            "description": "Full-stack integration patterns.",
            "youtube_id": "M5Vv1fN-4wI",
            "thumbnail_url": "https://img.youtube.com/vi/M5Vv1fN-4wI/0.jpg",
            "is_active": True
        }
    ])
    print("Database Seeded Successfully!")

if __name__ == "__main__":
    seed_db()