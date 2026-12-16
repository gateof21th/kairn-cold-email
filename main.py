"""Cold email formula: fill the brackets, delete the labels, send."""

ENTRY = """SUBJECT (pick one):
1. {{first_name}}, quick idea for {{company}}
2. {{pain_point}} at {{company}}?
3. Saw {{trigger}} — worth a look?

OPENER:
Hi {{first_name}} — saw {{specific_detail: their launch, hire, post, result}}. Most {{role}}s I talk to say {{pain_point}} eats their week.
(E.g. "Hi Ana — saw the second warehouse. Most ops leads say stock counts eat their week.")

BODY:
We help {{similar_companies}} fix that: {{product}} {{one_line_outcome}}, without {{usual_hassle}}. {{proof: named customer + number}}.

CTA:
Open to a 15-min look Thursday? Not relevant? Say so and I'll close the loop.
— {{your_name}}, {{company}}

FOLLOW-UP (3 days later, same thread):
{{first_name}}, floating this up once. If {{pain_point}} isn't a priority now, a one-word "later" works — I'll check back then.

KEY: {{trigger}} = what just changed for them; {{specific_detail}} = proof you looked; {{proof}} = real result, never a claim. Bracket takes over a minute to fill? Wrong prospect, not wrong email.
"""

import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
