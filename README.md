# MeetBrute-# Wordlist Combiner & Generator (1 Crore Cap)

A streaming Python utility that reads words from `rockyou.txt` (optional), merges user-supplied custom words and combinations, and writes up to **1,00,00,000 (10,000,000)** password candidates to an output file without loading the entire dataset into RAM.

## Authorization & Scope
Use this tool only on systems, applications, and accounts that you own or have explicit written authorization to test.

## Requirements
* Python 3.8 or higher (uses only standard library modules: `itertools` and `pathlib`)
* Sufficient free disk space (roughly **90–150 MB** for a 10,000,000-line wordlist, depending on candidate length)

## Setup
Save the generator script as `generate_wordlist.py` and place this documentation in the same folder as `README.md`.

```text
wordlist-tool/
├── generate_wordlist.py
└── README.md
Usage
Run the script from your terminal:

Bash
python3 generate_wordlist.py
When prompted:

Path to rockyou.txt: Enter the full or relative path to rockyou.txt, or press Enter to skip it.

Additional words: Enter comma-separated custom words (for example: portal,campus,admin).

Output filename: Press Enter to use wordlist_1cr.txt, or specify a custom filename.

How Candidate Generation Works
Base wordlist: Streams non-empty lines from rockyou.txt using errors="ignore" so invalid byte sequences do not crash the run.

Custom word mutations: Generates original, lowercase, capitalized, and uppercase forms paired with common numeric and symbol suffixes.

Custom word pairs: Combines distinct custom words with separators (_, @, or direct concatenation) and common suffixes.

Structured overflow: Fills remaining capacity up to TARGET_COUNT (10_000_000) using cycled base words and numeric suffixes.
