import os
from dotenv import load_dotenv
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# Load API key from .env
load_dotenv()  # expects OPENAI_API_KEY in your .env

# Load embeddings and FAISS index
embeddings = OpenAIEmbeddings()
vectorstore = FAISS.load_local(
    'faiss_index',
    embeddings,
    allow_dangerous_deserialization=True
)

# Initialize chat model
llm = ChatOpenAI(temperature=0)

# Prompt template: inject top-k contexts then question
template = """
You are a helpful assistant. Use the following extracted passages from documents to answer the question.
Cite each passage in parentheses by source filename and chunk_id.

{context}

Question: {question}
Answer:
"""
prompt = PromptTemplate(
    input_variables=['context', 'question'],
    template=template
)
chain = LLMChain(llm=llm, prompt=prompt)

def answer(query: str, k: int = 3):
    # Retrieve top-k similar chunks
    docs = vectorstore.similarity_search(query, k=k)
    # Build context string with simple citations
    pieces = []
    for d in docs:
        src = d.metadata['source']
        cid = d.metadata['chunk_id']
        txt = d.page_content.strip().replace('\n', ' ')
        pieces.append(f"{src} (chunk {cid}): {txt}")
    context = "\n\n".join(pieces)

    # Run LLM chain
    resp = chain.run(context=context, question=query)
    print("\n— Answer —")
    print(resp.strip())
    print("\n— Sources —")
    for d in docs:
        print(f"- {d.metadata['source']} (chunk {d.metadata['chunk_id']})")

if __name__ == "__main__":
    # Interactive loop
    print("RAG QA Demo — type a question, or 'exit' to quit.")
    while True:
        q = input("\n> ")
        if not q or q.lower() in ('exit', 'quit'):
            break
        answer(q)
