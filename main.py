# SPDX-License-Identifier: MIT
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. Deterministic, offline, stdlib-only.
"""

import os

LINE = (
    "Thank you for your email. I am out of office. "
    "Prompt 10,000 asked me to apologize to a printer. "
    "I have apologized to my last printer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        # No trailing newline: the file is exactly the one line, so the
        # 1-160 character gate counts the line itself and nothing else.
        f.write(LINE)


if __name__ == "__main__":
    main()
