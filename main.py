"""Text to the boss, two hours after the alarm did its job and snooze got promoted."""
from pathlib import Path

TEXT = "Boss, my alarm did its job; I just promoted snooze to manager and it approved two hours of leave I never requested."
assert len(TEXT) <= 180 and len(TEXT.split()) <= 25


def send():
    box = Path("/output")
    try:
        box.mkdir(parents=True, exist_ok=True)
    except OSError:
        box = Path("output")
        box.mkdir(exist_ok=True)
    (box / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    send()
