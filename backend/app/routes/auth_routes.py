import jwt
import datetime
import bcrypt
from flask import Blueprint, request, jsonify, current_app
from ..extensions import mongo

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400

    user = mongo.db.users.find_one({"email": email})

    if user and bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
        payload = {
            'user_id': str(user['_id']),
            'email': user['email'],
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        }
        
        secret_key = current_app.config.get('JWT_SECRET', 'super-secret-key')
        token = jwt.encode(payload, secret_key, algorithm="HS256")
        
        # Ensure token is a string (PyJWT 2.0+ does this automatically)
        return jsonify({
            "token": token,
            "user": {
                "name": user.get('name', 'User'),
                "email": user['email']
            }
        }), 200
    
    return jsonify({"message": "Invalid credentials"}), 401

@auth_bp.route('/me', methods=['GET']) # Renamed to match "GET /auth/me" requirement
def get_profile():
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return jsonify({"message": "Token missing"}), 401
    
    token = auth_header.split(" ")[1]
    secret_key = current_app.config.get('JWT_SECRET', 'super-secret-key')

    try:
        decoded = jwt.decode(token, secret_key, algorithms=["HS256"])
        user = mongo.db.users.find_one({"email": decoded['email']})
        return jsonify({
            "name": user.get('name'),
            "email": user.get('email')
        }), 200
    except jwt.ExpiredSignatureError:
        return jsonify({"message": "Token expired"}), 401
    except jwt.InvalidTokenError:
        return jsonify({"message": "Invalid token"}), 401