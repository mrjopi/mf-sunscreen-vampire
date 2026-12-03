import os

ENTRY = "SPF 50, $9.99: one coat at dawn, and the vampire who hasn't seen noon in 400 years can finally return a library book 398 years overdue."

def check_entry(entry: str) -> None:
    if not entry or not entry.strip():
        raise SystemExit("entry gate: ENTRY is empty")
    if not isinstance(entry, str):
        raise SystemExit("entry gate: ENTRY is not a string")
    if not (1 <= len(entry) <= 199):
        raise SystemExit(f"entry gate: ENTRY is {len(entry)} chars, must be 1-199 (competition.yaml gate)")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("entry gate: ENTRY is not valid UTF-8")


check_entry(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    raise SystemExit("entry gate: entry.txt does not match ENTRY after write")
print(f"ok: entry.txt written and verified ({len(ENTRY)} chars)")
