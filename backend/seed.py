import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def seed_videos():
    mongo_uri = os.getenv("MONGO_URI")
    
    # Create the client
    client = MongoClient(mongo_uri)
    
    # FIX: Use get_default_database() or specify the name explicitly
    # This ignores the ?retryWrites=... part of the string
    db = client.get_database("videoApp") 
    
    print(f"Connecting to database: {db.name}")

    # Clear existing
    db.videos.delete_many({})

    sample_videos = [
        {
            "title": "How Startups Fail",
            "description": "Lessons from real founders.",
            "youtube_id": "dQw4w9WgXcQ", 
            "thumbnail_url": "https://img.youtube.com/vi/dQw4w9WgXcQ/0.jpg",
            "is_active": True
        },
        {
            "title": "The API-First Revolution",
            "description": "Why building backends first is the future.",
            "youtube_id": "30PjV28-G8o",
            "thumbnail_url": "https://img.youtube.com/vi/30PjV28-G8o/0.jpg",
            "is_active": True
        }
    ]

    db.videos.insert_many(sample_videos)
    print("✅ Successfully seeded Cluster0!")

if __name__ == "__main__":
    seed_videos()