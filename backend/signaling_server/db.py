import os
from flask_pymongo import PyMongo
from dotenv import load_dotenv
from flask import Flask

load_dotenv("../flask_api/.env")

mongo = PyMongo()

def init_mongo():
    app = Flask(__name__)
    app.config["MONGO_URI"] = os.getenv("MONGO_URI")

    mongo.init_app(app)
    return mongo