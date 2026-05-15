
from backend.rag_pipeline import ingest_pdf


pdf_path = "uploads/sample.pdf"

vectorstore, chunks = ingest_pdf(pdf_path)

print("\nSUCCESS")
print(f"Total chunks: {len(chunks)}")
print("\nFirst Chunk:\n")
print(chunks[0])

