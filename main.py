"""The One-Sentence Debugging Rule (make.fun entry).

Writes a single debugging rule, 200 characters or fewer, to /output/entry.txt.
The rule names one real trap — a call that returns success while nothing
actually changed — and hands over a concrete move: assert the side effect.
"""

import os

RULE = (
    "If a call returns success but nothing changed, don't trust the "
    "return code; assert the side effect happened, because a silent "
    "success hides the bug longer than any crash."
)


def main() -> None:
    if not 1 <= len(RULE) <= 200:
        raise SystemExit(f"rule is {len(RULE)} characters, must be 1-200")
    if not RULE.strip():
        raise SystemExit("rule must not be only whitespace")
    output_path = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
