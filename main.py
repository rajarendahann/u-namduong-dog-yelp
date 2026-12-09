import os
from pathlib import Path
import shutil

def main():
    """Copy entry.txt to /output/entry.txt deterministically."""
    src = Path(os.environ.get('MAKEFUN_BOT_DIR', '.')) / 'entry.txt'
    out_dir = Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, out_dir / 'entry.txt')

if __name__ == '__main__':
    main()
