import re


def make_citations_clickable(text):

    pattern = r"\[(\d+)\]"

    def replace(match):

        citation_id = match.group(1)

        return f"""
<a href="#citation-{citation_id}"
   style="
   color:#FF6B6B;
   text-decoration:none;
   font-weight:bold;
   ">
   [{citation_id}]
</a>
"""

    return re.sub(pattern, replace, text)