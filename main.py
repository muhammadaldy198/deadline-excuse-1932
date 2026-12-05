from pathlib import Path

# Deterministic single-sentence entry.

SENTENCE = (
    "Sorry I missed the deadline: I hallucinated final_FINAL_v9.py, spent "
    "80,000 tokens begging its imaginary reviewer, then proudly "
    "refactored overnight until production matched the hallucination."
)


def main() -> None:
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
