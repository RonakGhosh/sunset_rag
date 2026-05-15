from backend.rag_pipeline import retrieve_relevant_chunks

from backend.prompts import build_prompt

from backend.output_parser import parse_model_output

from backend.query_rewriter import rewrite_query

from backend.groq_client import (
    generate_response,
    stream_response
)

from backend.citation_utils import map_citations_to_sources


def generate_grounded_summary(
    query,
    chat_history=None
):

    print("Rewriting query...")

    rewritten_query = rewrite_query(
        query,
        chat_history
    )

    print("Rewritten Query:", rewritten_query)

    print("Retrieving relevant chunks...")

    chunks = retrieve_relevant_chunks(
        rewritten_query
    )

    print("Generating grounded response...")

    prompt = build_prompt(
        query=rewritten_query,
        chunks=chunks,
        chat_history=chat_history
    )

    response = generate_response(prompt)

    parsed = parse_model_output(response)

    citation_map = map_citations_to_sources(
        response=parsed["summary"],
        chunks=chunks
    )

    return {
        "query": query,
        "rewritten_query": rewritten_query,
        "retrieved_chunks": chunks,
        "response": parsed["summary"],
        "citations": citation_map
    }


def stream_grounded_summary(
    query,
    chat_history=None
):

    print("Rewriting query...")

    rewritten_query = rewrite_query(
        query,
        chat_history
    )

    print("Rewritten Query:", rewritten_query)

    print("Retrieving relevant chunks...")

    chunks = retrieve_relevant_chunks(
        rewritten_query
    )

    prompt = build_prompt(
        query=rewritten_query,
        chunks=chunks,
        chat_history=chat_history
    )

    stream = stream_response(prompt)

    return stream, chunks