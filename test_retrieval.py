
from backend.rag_pipeline import retrieve_relevant_chunks


query = "What is the main topic of the document?"

results = retrieve_relevant_chunks(query)

for i, chunk in enumerate(results):
    print(f"\n--- Chunk {i+1} ---\n")
    print(chunk)
