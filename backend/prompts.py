
EVIDENCE_PROMPT = """
You are an expert research assistant.

Your task is to answer the user's query using ONLY the provided context.

First:
Extract the most relevant evidence passages.

Then:
Generate a concise grounded summary.

Rules:
- Use ONLY provided context
- Do NOT hallucinate
- Copy evidence verbatim
- Add citations to supported statements
- Every factual statement should have citation
- Use at most 5 evidence passages

OUTPUT FORMAT:

EVIDENCE:
[1] evidence text
[2] evidence text

SUMMARY:
Grounded summary with citations.
"""

def build_prompt(query, chunks, chat_history=None):

    formatted_context = []

    for chunk in chunks:

        formatted_context.append(
            f"[{chunk['citation_id']}] {chunk['text']}"
        )

    context = "\n\n".join(formatted_context)

    history = ""

    if chat_history:

        history = build_chat_history(chat_history)

    return f"""
{EVIDENCE_PROMPT}

PREVIOUS CONVERSATION:
{history}

QUERY:
{query}

CONTEXT:
{context}
"""



def build_chat_history(chat_history):

    history_text = ""

    for turn in chat_history:

        history_text += f"""
USER:
{turn['user']}

ASSISTANT:
{turn['assistant']}
"""

    return history_text

