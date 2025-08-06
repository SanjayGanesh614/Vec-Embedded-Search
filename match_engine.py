import pymongo
from dotenv import load_dotenv
import os

load_dotenv()

mongo_url = os.getenv("MongoURL")

client = pymongo.MongoClient(mongo_url)
db = client.sample_mflix
collection = db.movies


items = collection.find().limit(5)

for item in items:
    print(item)


