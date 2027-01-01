"""
ai_advisor.py
-------------
A lightweight rule-based "expert system" that reasons about scan
findings and produces a prioritized, plain-language explanation.

Why call this "AI"? Expert systems - encoding human expert knowledge
as rules and using an inference step to reach a conclusion - are a
classic, well-established branch of artificial intelligence, used in
security tools long before large language models existed. This module
deliberately uses NO external API and NO paid service: everything
runs locally, which also makes it fully reproducible and free to run.

If you later want to extend this project, ai_advisor.py is the
natural place to plug in a real LLM (e.g. the Claude or OpenAI API):
you would replace score_finding()/explain_finding() with a prompt
that sends the findings and asks the model to reason about them.
That upgrade path is intentionally left as a documented next step.
"""

import json
from pathlib import Path

RULES_PATH = Path(__file__).parent / "rules" / "port_rules.json"

RISK_WEIGHT = {
    "critical": 4,
    "high": 3,
    "medium": 2,
    "low": 1,
    "info": 0,
}


def load_rules() -> dict:
    with open(RULES_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def analyze_findings(findings: list[dict]) -> list[dict]:
    """
    Takes the raw open-port findings from scanner.py and enriches
    each one with a risk rating, a plain-language reason, and a
    recommendation - then sorts them so the most urgent issue is
    listed first. This sorting-by-severity step is the "decision"
    part of the expert system.
    """
    rules = load_rules()
    analyzed = []

    for finding in findings:
        port_str = str(finding["port"])
        rule = rules.get(port_str)

        if rule:
            entry = {
                **finding,
                "known_service": rule["service"],
                "risk": rule["risk"],
                "reason": rule["reason"],
                "recommendation": rule["recommendation"],
            }
        else:
            entry = {
                **finding,
                "known_service": finding["service_detected"],
                "risk": "unknown",
                "reason": "This port is not in the local knowledge base yet.",
                "recommendation": "Manually research this service and confirm it needs to be exposed.",
            }

        analyzed.append(entry)

    analyzed.sort(key=lambda e: RISK_WEIGHT.get(e["risk"], 0), reverse=True)
    return analyzed


def summarize(analyzed: list[dict]) -> str:
    """
    Produces a short natural-language summary sentence, the kind of
    headline you'd want at the top of a report.
    """
    counts = {}
    for entry in analyzed:
        counts[entry["risk"]] = counts.get(entry["risk"], 0) + 1

    parts = [f"{count} {risk}" for risk, count in counts.items() if risk != "info"]
    if not parts:
        return "No significant risks were found among the open ports."

    return "Found " + ", ".join(parts) + " risk finding(s) that should be reviewed."


if __name__ == "__main__":
    from scanner import load_sample_scan

    findings = load_sample_scan()
    results = analyze_findings(findings)

    print(summarize(results))
    print()
    for r in results:
        print(f"[{r['risk'].upper()}] Port {r['port']} - {r['known_service']}")
        print(f"  Why: {r['reason']}")
        print(f"  Fix: {r['recommendation']}\n")
