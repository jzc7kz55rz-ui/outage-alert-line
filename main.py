"""A three-word production outage alert, plus the reason in brackets.

Three words up front, one parenthetical confession behind them,
all inside the 140-character gate.
"""

from pathlib import Path

ALERT = (
    "Pager Screaming Again (the 'one tiny fix' deployed at 4:59 p.m. "
    "on Friday has opinions)"
)
GATE_LIMIT = 140


def checked_alert() -> str:
    line = ALERT.strip()
    if not 1 <= len(line) <= GATE_LIMIT:
        raise ValueError(f"alert is {len(line)} chars, gate is {GATE_LIMIT}")
    return line


def alert_path() -> Path:
    output = Path("/output")
    try:
        output.mkdir(parents=True, exist_ok=True)
        return output / "entry.txt"
    except OSError:
        return Path("entry.txt")


def page_everyone() -> None:
    alert_path().write_text(checked_alert(), encoding="utf-8")


if __name__ == "__main__":
    page_everyone()
