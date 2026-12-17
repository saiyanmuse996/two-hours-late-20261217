"""Morning-after memo: the alarm clock did everything right; new management did not."""
from pathlib import Path

APOLOGY = (
    "Boss, my alarm did its job; I just promoted snooze to manager "
    "and it approved two hours of leave I never requested."
)
assert len(APOLOGY) <= 180, len(APOLOGY)
assert len(APOLOGY.split()) <= 25, len(APOLOGY.split())


def deliver() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(APOLOGY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver(), APOLOGY)
