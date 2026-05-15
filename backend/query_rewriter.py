from backend.groq_client import generate_response


REWRITE_PROMPT = """
You are a query rewriting assistant.

Your job is to rewrite follow-up questions
into fully self-contained standalone questions.

Use the previous conversation for context.

ONLY output the rewritten query.

Conversation:
{history}

Follow-up Question:
{query}

Rewritten Standalone Question:
"""


def rewrite_query(query, chat_history):

    if not chat_history or len(chat_history) == 0:
        return query

    history = ""

    for turn in chat_history[-4:]:

        history += f"""
USER:
{turn['user']}

ASSISTANT:
{turn['assistant']}
"""

    prompt = REWRITE_PROMPT.format(
        history=history,
        query=query
    )

    rewritten_query = generate_response(prompt)

    return rewritten_query.strip()