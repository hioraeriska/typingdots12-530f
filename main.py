"""Write the typing-dots one-liner to the output file."""

from pathlib import Path

LINE = (
    "Six minutes of dots after 'I got the Leeds job,' then nothing. "
    "I'd already handed in my notice. My boss threw a leaving party."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
