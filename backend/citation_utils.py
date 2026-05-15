
import re


def extract_citation_numbers(text):

    pattern = r"\[(\d+)\]"

    return list(set(re.findall(pattern, text)))


def map_citations_to_sources(response, chunks):

    citation_ids = extract_citation_numbers(response)

    citation_map = {}

    for chunk in chunks:

        citation_id = str(chunk["citation_id"])

        if citation_id in citation_ids:

            citation_map[citation_id] = {
                "text": chunk["text"],
                "source": chunk.get("source", "Unknown"),
                "page": chunk.get("page", 0)
            }
    return citation_map
