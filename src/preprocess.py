import os
import json
from langchain.text_splitter import CharacterTextSplitter

# Paths
DATA_DIR = 'data'
CHUNKS_DIR = os.path.join(DATA_DIR, 'chunks')
os.makedirs(CHUNKS_DIR, exist_ok=True)

# Chunker config
splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len
)

# Iterate over txt files
for filename in os.listdir(DATA_DIR):
    if not filename.endswith('.txt'):
        continue
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()
    chunks = splitter.split_text(text)
    base_name = filename.replace('.txt', '')
    for i, chunk in enumerate(chunks):
        chunk_data = {
            "text": chunk,
            "metadata": {
                "source": filename,
                "chunk_id": i
            }
        }
        chunk_filename = f"{base_name}_chunk_{i}.json"
        with open(os.path.join(CHUNKS_DIR, chunk_filename), 'w', encoding='utf-8') as cf:
            json.dump(chunk_data, cf, ensure_ascii=False, indent=2)
    print(f"Generated {len(chunks)} chunks for {filename}")
