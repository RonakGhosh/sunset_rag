import re


def parse_model_output(response):

    evidence = {}
    summary = response

    if "SUMMARY:" in response:

        parts = response.split("SUMMARY:")

        evidence_part = parts[0]
        summary = parts[1].strip()

        evidence_matches = re.findall(
            r"\[(\d+)\]\s*(.*)",
            evidence_part
        )

        for citation_id, text in evidence_matches:

            evidence[citation_id] = text.strip()

    return {
        "summary": summary,
        "evidence": evidence
    }