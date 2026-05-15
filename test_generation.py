
from backend.generation_pipeline import generate_grounded_summary


query = "Explain IPv4 addressing and scalability challenges."

result = generate_grounded_summary(query)

print("\nQUERY:\n")
print(result["query"])

print("\nRETRIEVED CHUNKS:\n")

for i, chunk in enumerate(result["retrieved_chunks"]):
    print(f"\n--- Chunk {i+1} ---\n")
    print(chunk)

print("\nFINAL RESPONSE:\n")
print(result["response"])


print("\nCITATION MAP:\n")

for citation, source in result["citations"].items():

    print(f"\n[{citation}]")
    print(source)
