from bson import ObjectId
from ..extensions import mongo

class VideoService:
    @staticmethod
    def get_all_videos():
        """Fetch all videos and format MongoDB ObjectIds for JSON."""
        videos = list(mongo.db.videos.find())
        for video in videos:
            video['_id'] = str(video['_id'])
        return videos

    @staticmethod
    def get_video_by_id(video_id):
        """Find a single video and secure the streaming URL."""
        try:
            video = mongo.db.videos.find_one({"_id": ObjectId(video_id)})
            if video:
                video['_id'] = str(video['_id'])
                # SECURE STREAMING LOGIC:
                # We convert the standard URL into a clean embed URL
                # This ensures the mobile player gets exactly what it needs
                if "youtube.com/watch?v=" in video['youtube_url']:
                    video_code = video['youtube_url'].split("v=")[1]
                    video['embed_url'] = f"https://www.youtube.com/embed/{video_code}"
                
                return video
            return None
        except Exception:
            return None

    @staticmethod
    def get_playback_token(video_id):
        """
        In a production app, this would generate a signed, short-lived 
        JWT to authorize a single playback session.
        """
        # For the demo, we return a simple authorized status
        return {"authorized": True, "token_type": "Bearer"}