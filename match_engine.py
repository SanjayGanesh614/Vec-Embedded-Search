import pymongo
from dotenv import load_dotenv
import os
import requests


load_dotenv()

mongo_url = os.getenv("MongoURL")


client = pymongo.MongoClient(mongo_url)
db = client.sample_mflix
collection = db.movies

hf_token = os.getenv("HF_TOKEN")
embedding_url = "https://router.huggingface.co/hf-inference/models/sentence-transformers/all-MiniLM-L6-v2/pipeline/sentence-similarity"

def generate_embedding(text: str) -> list[float]:

    response = requests.post(
        embedding_url,
        headers={"Authorization": f"Bearer {hf_token}"},
        json={"inputs":text})

    if  response.status_code !=200:
        raise ValueError(f"Request Failed with status code {response.status_code}: {response.text}")

    return response.json()

print(generate_embedding("Sanjay is the best"))