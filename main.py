"""Birthday excuse entry: one human line, written to /output/entry.txt."""

import os

# The excuse is assembled in the edit below; this scaffold only
# handles the output contract (single line plus trailing newline).
EXCUSE = (
    "I remembered at 2:47 a.m. and wrote your birthday on my hand, "
    "then washed it off before coffee — I didn't forget you, "
    "I just destroyed the evidence like a very clean criminal."
)


def emit(text: str) -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(len(text))


if __name__ == "__main__":
    emit(EXCUSE)
