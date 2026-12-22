from pathlib import Path
import os, shutil
src=Path(__file__).resolve().parent/'short-video-studio'
dst=Path(os.environ.get('CODEX_HOME') or Path.home()/'.codex')/'skills'/src.name
if dst.exists(): raise SystemExit(f'Already exists, no overwrite: {dst}')
shutil.copytree(src,dst)
print(dst)
