# Authored for this entry: a dead houseplant's one-sentence excuse.
import os

ENTRY = (
    "I died in March; on your nine-day holiday Mrs Alvarez watered my "
    "brown stick twice, turned it to the sun, and still sends you "
    "photos: 'he looks peaceful.'"
)

def main() -> None:
    assert ENTRY.isascii()
    assert 1 <= len(ENTRY) <= 195
    output_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
