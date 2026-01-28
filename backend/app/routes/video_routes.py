from flask import Blueprint, jsonify
from bson import ObjectId
from ..extensions import mongo

video_bp = Blueprint('video', __name__)

@video_bp.route('/dashboard', methods=['GET'])
def get_dashboard():
    # Fetch only active videos from MongoDB
    videos = list(mongo.db.videos.find({"is_active": True}))
    for v in videos:
        v['_id'] = str(v['_id'])
    return jsonify(videos), 200

@video_bp.route('/video/<id>/stream', methods=['GET'])
def get_stream(id):
    video = mongo.db.videos.find_one({"_id": ObjectId(id)})
    if not video:
        return jsonify({"error": "Not found"}), 404
    
    # Implementing masking: Backend generates the embed-safe URL
    masked_url = f"https://www.youtube.com/embed/{video['youtube_id']}?rel=0&controls=1"
    
    return jsonify({
        "video_id": str(video['_id']),
        "playback_url": masked_url,
        "title": video['title']
    }), 200