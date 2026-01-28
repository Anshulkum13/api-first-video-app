from app.extensions import mongo
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app.services.video_service import get_dashboard_videos, get_video_stream_url

video_bp = Blueprint('video', __name__)

@video_bp.route('/dashboard', methods=['GET'])
@jwt_required() # Ensures the user is logged in
def dashboard():
    videos = get_dashboard_videos()
    return jsonify(videos), 200

@video_bp.route('/video/<video_id>/stream', methods=['GET'])
@jwt_required()
def stream(video_id):
    playback_token = request.args.get('token')
    
    # Delegate the URL masking logic to the service
    result = get_video_stream_url(video_id, playback_token)
    
    if not result:
        return jsonify({"msg": "Invalid playback token"}), 403
        
    return jsonify(result), 200