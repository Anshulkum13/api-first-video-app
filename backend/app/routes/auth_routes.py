from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.extensions import mongo, bcrypt # Assuming you have these in extensions.py
from bson import ObjectId

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/auth/signup', methods=['POST'])
def signup():
    data = request.get_json()
    if not data.get('email') or not data.get('password'):
        return jsonify({"msg": "Missing fields"}), 400

    if mongo.db.users.find_one({"email": data['email']}):
        return jsonify({"msg": "User already exists"}), 400

    hashed_pw = bcrypt.generate_password_hash(data['password']).decode('utf-8')
    mongo.db.users.insert_one({
        "name": data.get('name'),
        "email": data['email'],
        "password": hashed_pw
    })
    return jsonify({"msg": "User created"}), 201

@auth_bp.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    user = mongo.db.users.find_one({"email": data.get('email')})

    if user and bcrypt.check_password_hash(user['password'], data.get('password')):
        # identity is the string version of the MongoDB ObjectId
        access_token = create_access_token(identity=str(user['_id']))
        return jsonify(access_token=access_token), 200

    return jsonify({"msg": "Invalid credentials"}), 401

@auth_bp.route('/auth/me', methods=['GET'])
@jwt_required()
def get_me():
    user_id = get_jwt_identity()
    user = mongo.db.users.find_one({"_id": ObjectId(user_id)})
    return jsonify({
        "name": user.get('name'),
        "email": user.get('email')
    }), 200