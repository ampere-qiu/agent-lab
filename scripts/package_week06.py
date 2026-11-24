"""Rebuild the solution-free Week 6 student download from reviewed sources."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    'README.md', 'NOTICE.md', 'requirements.txt', 'week06_common.py',
    '.env.example', 'assets/wayne_training_note.png',
    'assets/emails.json', 'assets/wayne_training_note.txt',
)

if __name__ == '__main__':
    with ZipFile(ROOT / 'docs/downloads/week06-starter.zip', 'w', ZIP_DEFLATED) as archive:
        for name in FILES:
            archive.write(ROOT / 'week06-starter' / name, 'week06-exercises/' + name)
