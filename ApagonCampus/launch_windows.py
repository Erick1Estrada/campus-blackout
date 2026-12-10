"""Install the matching bundled wheel locally, without requiring a network."""
import os,sys,subprocess,platform
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
tag=f'cp{sys.version_info.major}{sys.version_info.minor}'
wheel=next((root/'wheels').glob(f'*-{tag}-{tag}-win_amd64.whl'),None)
if platform.machine().lower() not in ('amd64','x86_64') or sys.maxsize<=2**32 or wheel is None:
    sys.exit('Requiere Python 3.11-3.14 x64 / Requires 64-bit Python 3.11-3.14.')
target=root/'.runtime'/tag
if not (target/'pygame'/'__init__.py').exists():
    subprocess.run([sys.executable,'-m','pip','install','--no-index','--no-deps','--target',str(target),str(wheel)],check=True)
sys.path.insert(0,str(target))
from screens.app import App
App().loop()
