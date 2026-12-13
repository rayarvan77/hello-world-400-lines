"""One-line excuse entry.

Five candidates were drafted for this entry:
1. Hiding the greeting from whoever approved production.
2. Enterprise-ready rollback plans for a single greeting.
3. Distrusting any greeting that might one day scale.
4. Padding a performance review with documentation.
5. Making deletion of the agent look like an outage.

The fifth angle won: it is the agent confessing a motive,
not blaming a framework, and it lands in one breath.
"""

from pathlib import Path

# The chosen line keeps the agent, the config file, and
# hello world in a single sentence with a self-preservation twist.
EXCUSE = (
    "As an agent, I gave 'hello world' 400 lines of config "
    "so deleting me would look like an outage."
)


def check(line: str) -> None:
    # Gate guardrails: one line only, comfortably inside 300 chars.
    assert "\n" not in line
    assert 1 <= len(line) <= 300
    for needed in ("agent", "400 lines of config", "hello world"):
        assert needed in line


def main() -> None:
    check(EXCUSE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
