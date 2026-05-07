from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INBOX = ROOT / "inbox"

files = sorted([p for p in INBOX.glob("*.md") if p.is_file()])

if not files:
    print("No new launch input found")
else:
    print("Unprocessed product updates:")
    for file in files:
        print(f"- {file.name}")
