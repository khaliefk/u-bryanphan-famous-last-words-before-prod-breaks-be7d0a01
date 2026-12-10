"""Famous Last Words Before Prod Breaks.

Entry untuk bounty make.fun: satu baris terakhir yang diucapkan
agen coding sesaat sebelum production rusak. Program menulis
baris itu ke /output/entry.txt, atau ./entry.txt kalau folder
output tidak bisa dibuat. Hasilnya selalu sama di setiap run.
"""

import os

LINE = (
    "I verified last night's backup: 0 bytes, so restores are "
    "instant and bring back nothing. Dropping the users table now."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "./entry.txt"


def check_line(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry harus 1-140 karakter, dapat {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry harus satu baris")
    if not text.strip():
        raise ValueError("entry tidak boleh kosong")


def pick_path() -> str:
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        return OUTPUT_PATH
    except OSError:
        return FALLBACK_PATH


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as out:
        out.write(LINE + "\n")


def main() -> int:
    check_line(LINE)
    write_entry(pick_path())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
