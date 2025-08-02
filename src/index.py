import os
import json
from dotenv import load_dotenv
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS

# Load API key from .env
load_dotenv()
# Make sure you have OPENAI_API_KEY in your .env

# Paths
CHUNKS_DIR = os.path.join('data', 'chunks')
INDEX_DIR = 'faiss_index'
os.makedirs(INDEX_DIR, exist_ok=True)

# Read all chunk texts and metadata
texts = []
metadatas = []
for fname in os.listdir(CHUNKS_DIR):
    if not fname.endswith('.json'):
        continue
    path = os.path.join(CHUNKS_DIR, fname)
    with open(path, 'r', encoding='utf-8') as f:
        chunk = json.load(f)
    texts.append(chunk['text'])
    metadatas.append(chunk['metadata'])

print(f"Loaded {len(texts)} chunks for indexing.")

# Initialize embeddings
embeddings = OpenAIEmbeddings()

# Build the FAISS index, this will embed all texts under the hood and store vectors + metadata
vectorstore = FAISS.from_texts(texts, embeddings, metadatas=metadatas)

# Persist to disk
vectorstore.save_local(INDEX_DIR)
print(f"FAISS index saved to ./{INDEX_DIR}/")
