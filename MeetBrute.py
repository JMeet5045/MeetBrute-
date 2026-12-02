import itertools
from pathlib import Path

TARGET_COUNT = 10_000_000
COMMON_SUFFIXES = [
    "", "1", "123", "1234", "12345", "123456", "!", "@", "#", "$",
    "2024", "2025", "2026", "@123", "#123", "!" * 1, "01", "99", "007", "321"
]


def load_rockyou(path_str: str):
    p = Path(path_str.strip())
    if not path_str.strip() or not p.is_file():
        return
    with p.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            word = line.rstrip("\r\n")
            if word:
                yield word


def generate_candidates(rockyou_path: str, custom_words: list[str]):
    # 1. Stream words from rockyou.txt
    for w in load_rockyou(rockyou_path):
        yield w

    # 2. Custom words + common suffixes and case variants
    for cw in custom_words:
        variants = {cw, cw.lower(), cw.capitalize(), cw.upper()}
        for v in variants:
            yield v
            for s in COMMON_SUFFIXES:
                yield f"{v}{s}"
                if s:
                    yield f"{v}@{s}"

    # 3. Pairwise combinations of custom words
    for a, b in itertools.permutations(custom_words, 2):
        yield f"{a}{b}"
        yield f"{a}_{b}"
        yield f"{a}@{b}"
        for s in ["", "123", "@123", "!"]:
            yield f"{a}{b}{s}"

    # 4. Fill remaining slots up to 1 crore with structured combinations
    base_pool = custom_words if custom_words else ["pass", "user", "admin", "test", "secret"]
    for word in itertools.cycle(base_pool):
        for n in range(10_000_000):
            yield f"{word}{n}"
            yield f"{word}@{n}"


def main():
    rockyou_path = input("Path to rockyou.txt (press Enter to skip): ").strip()
    extra_raw = input("Enter additional words separated by commas (e.g. admin,corp,gujarat): ").strip()
    out_file = input("Output filename [default: wordlist_1cr.txt]: ").strip() or "wordlist_1cr.txt"

    custom_words = [w.strip() for w in extra_raw.split(",") if w.strip()]

    written = 0
    seen = set()
    # Cap seen set memory at 2M entries; once full, stream remaining combinations directly
    MAX_SEEN = 2_000_000

    with open(out_file, "w", encoding="utf-8", errors="ignore") as out:
        for candidate in generate_candidates(rockyou_path, custom_words):
            if written >= TARGET_COUNT:
                break
            if len(seen) < MAX_SEEN:
                if candidate in seen:
                    continue
                seen.add(candidate)
            out.write(candidate + "\n")
            written += 1

    print(f"Done. Wrote {written} passwords to '{out_file}'.")


if __name__ == "__main__":
    main()
