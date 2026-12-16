"""Emit a copy-paste cold email formula that fits any product."""

import os

SECTIONS = [
    "SUBJECT (pick one):",
    "1) {{first_name}}, quick idea for {{company}}",
    "2) Saw {{trigger}} — worth a look?",
    "3) {{pain}} at {{company}}?",
    "",
    "OPENER (keep it true):",
    "Hi {{first_name}} — noticed {{trigger: launch, hire, post}} at",
    "{{company}}. Teams then usually hit {{pain}} before fixing it.",
    "",
    "PITCH (outcome first):",
    "We help {{similar_team}} get {{measurable_outcome}} with {{product}}",
    "in {{timeframe}}, without {{feared_hassle}}.",
    "Proof: {{one_number_or_named_result}}.",
    "",
    "CALL TO ACTION (one ask):",
    "Open to 15 minutes on {{day}}? I will bring two ideas for {{company}}",
    "— if neither fits, I will close the loop.",
    "",
    "SIGN-OFF:",
    "{{your_name}} · {{role}} · {{one_line_credibility}}",
    "",
    "FOLLOW-UP (send 3 days later, same thread):",
    "Floating this up, {{first_name}} — should I send the two ideas here",
    "instead, or is {{pain}} already handled? Either answer helps.",
    "",
    "RULES: fill every bracket, delete any claim you cannot prove,",
    "read it aloud once, and stop at one ask per email.",
]


def build_entry() -> str:
    body = "\n".join(SECTIONS).strip()
    if not 1 <= len(body) <= 1000:
        raise ValueError(f"entry is {len(body)} chars, gate is 1-1000")
    for required in ("SUBJECT", "OPENER", "CALL TO ACTION", "FOLLOW-UP"):
        if required not in body:
            raise ValueError(f"missing section: {required}")
    if body.count("{{") < 10:
        raise ValueError("formula needs enough fill-in placeholders")
    return body


def main() -> None:
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
