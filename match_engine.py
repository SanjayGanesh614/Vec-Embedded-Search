from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def clean_text(text):
    return text.strip().lower().replace('\n',' ')

def format_skill(skills):
    return ", ".join([f"{skill['name'] ({skill['level']})}" for skill in skills])

def format_domain(domains):
    return ", ".join(domains)

def format_roles(roles):
    return ", ".join(roles)