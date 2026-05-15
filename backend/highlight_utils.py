import re


def highlight_query_terms(text, query):

    query_words = query.split()

    highlighted_text = text

    for word in query_words:

        if len(word.strip()) < 2:
            continue

        pattern = re.compile(
            re.escape(word),
            re.IGNORECASE
        )

        highlighted_text = pattern.sub(
            lambda match:
            f"<mark>{match.group(0)}</mark>",
            highlighted_text
        )

    return highlighted_text