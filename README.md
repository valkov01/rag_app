# RAG app for user queries based on a small dataset of documents

A simple Retrieval-Augmented Generation (RAG) demo that:

1. Fetches 10 sample Wikipedia article summaries  
2. Chunks them into passages  
3. Indexes them with FAISS + OpenAI embeddings  
4. Offers an interactive CLI to ask questions and get LLM-powered answers with cited sources

---

## 🚀 Getting Started

### 1. Clone & Install
```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
python3 -m venv .venv
source .venv/bin/activate     # macOS/Linux
.\.venv\Scripts\activate    # Windows
pip install -r requirements.txt
```

### 2. Set Up Your Environment
Create a file named `.env` in the project root with:
```bash
OPENAI_API_KEY=sk-<your-key-here>
```
> **Note:** Never commit your `.env` to Git! It’s already listed in `.gitignore`.

### 3. Run the Pipeline

1. **Ingest** Wikipedia summaries  
   ```bash
   python src/ingest.py
   ```
   Saves 10 `.txt` files under `data/`.

2. **Preprocess** into chunks  
   ```bash
   python src/preprocess.py
   ```
   Creates JSON chunk files under `data/chunks/`.

3. **Index** with FAISS  
   ```bash
   python src/index.py
   ```
   Persists a FAISS index under `faiss_index/`.

4. **Query** the RAG demo  
   ```bash
   python src/retrieve_and_generate.py
   ```
   Interactive prompt: type questions, get answers with cited source chunks.

---

### ⚡ Quick Start: Skip to Query

Since you already have `data/chunks/` and `faiss_index/` in this repo, you can skip ingestion, preprocessing, and indexing:

```bash
python src/retrieve_and_generate.py
```

This will launch the CLI directly using your existing data and index.

---

## ⚙️ Configuration & Dependencies

- **Python 3.10+**  
- **Key libraries** (see `requirements.txt` for pinned versions):  
  - `wikipedia` (fetch article summaries)  
  - `langchain` / `langchain-openai` / `langchain-community`  
  - `faiss-cpu`  
  - `openai`  
  - `python-dotenv`

---

## 🔍 Scalability Considerations

**Sharding & Partitioning**: split large corpora into multiple FAISS indexes for parallel queries  
**Distributed Retrieval**: host on multiple machines or use GPU-accelerated FAISS  
**Incremental Indexing**: add/remove vectors without full rebuild for streaming data  
**Hybrid Filtering**: use an inverted index (e.g., Elasticsearch) to preselect candidates  
**Managed Vector Stores**: consider Pinecone, Qdrant, or Milvus for built-in replication & auto-scaling  
**Monitoring**: track index size, query latency, and recall metrics  

---

## ✍️ License & Attribution

This demo uses Wikipedia content under the [Creative Commons Attribution-ShareAlike License](https://creativecommons.org/licenses/by-sa/3.0/).