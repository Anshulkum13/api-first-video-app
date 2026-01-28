import certifi
from flask_pymongo import PyMongo
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager

# We use tlsCAFile here to fix the SSL Handshake error
mongo = PyMongo(tlsCAFile=certifi.where())
mongo = PyMongo(tlsAllowInvalidCertificates=True)
bcrypt = Bcrypt()
jwt = JWTManager()