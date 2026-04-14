import os
from pymongo import MongoClient

MONGO_URL = os.getenv('MONGO_URL', 'mongodb://mongodb:27017')
client = MongoClient(MONGO_URL)
db = client['escola']
alunos_collection = db['alunos']
