from flask_pymongo import PyMongo

# Initialize PyMongo without an app context. 
# It will be bound to the app in create_app() using init_app().
mongo = PyMongo()