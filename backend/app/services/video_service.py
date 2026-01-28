import jwt
import datetime
from flask import current_app
from app.extensions import mongo # Assuming you initialized mongo in extensions.py
from bson import ObjectId

def get_dashboard_videos():
    # Fetch 2 videos
    videos = list(mongo.db.videos.find({"is_active": True}).limit(2))
    
    for v in videos:
        # Sign a short-lived token specifically for this video
        v['playback_token'] = jwt.encode({
            'video_id': str(v['_id']),
            'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
        }, current_app.config['JWT_SECRET_KEY'], algorithm="HS256")
        
        v['id'] = str(v['_id'])
        # CRITICAL: Remove the sensitive ID
        del v['_id']
        del v['youtube_id'] 
        
    return videos

def get_video_stream_url(video_id, token):
    try:
        # Verify the playback token
        payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=["HS256"])
        
        if payload['video_id'] != video_id:
            return None

        video = mongo.db.videos.find_one({"_id": ObjectId(video_id)})
        return {
            "stream_url": f"https://www.youtube.com/embed/{video['youtube_id']}?controls=1&autoplay=1"
        }
    except Exception as e:
        return None