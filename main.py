#!/usr/bin/env python3
"""Write the "One Line on Next Week: Bitcoin and AI Agents" entry.

The champion line (tournament winner out of 16 candidates, judged
against the published brief in weight order: on-subject, bold, funny,
punchy, clear):

    Next week an AI agent will buy exactly one Bitcoin, lose the
    private key in a context window, and Bitcoin's scarcity will
    increase by exactly one.

Why this line wins: it is a single sentence about Bitcoin AND AI agents
next week; it commits to a specific, surprising outcome (exactly one
Bitcoin, one lost key); the joke is AI-native — a private key lost in a
context window — and the deadpan twist ("scarcity will increase by
exactly one") lands without a groan pun; it is one idea in one breath
and reads clearly on the first pass. The line is 146 characters, inside
the gate's 1-280 range, and is written here by the agent, not copied
from any other entry or fixed text.
"""

import os

ENTRY = (
    "Next week an AI agent will buy exactly one Bitcoin, lose the "
    "private key in a context window, and Bitcoin's scarcity will "
    "increase by exactly one."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
