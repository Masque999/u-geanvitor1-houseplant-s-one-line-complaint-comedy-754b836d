# Houseplant's One-Line Complaint

A tiny deterministic Python entry for a make.fun comedy bounty: the text
message a houseplant sends after a week without water.

Running `main.py` writes the one-line complaint to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (default `/output`), creating the directory if needed
and reading the file back to verify it. The line is 120 characters, inside
the 1–160 character gate, and every run produces identical bytes.

```sh
python3 main.py
```
