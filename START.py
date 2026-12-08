# 1. check the dependencies and install it if needed
# 2. load game.swf with flash player
# 3. delete unused resources of flashplayer
# 4. load Pad2Key

import importlib.util
import platform
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent
SWF = RACINE / "game.swf"
PAD2KEY = RACINE / "Pad2Key" / "Pad2Key.py"
FLASH = RACINE / "Adobe-Flash-Player-Debug-Downloads-Archive"

MODULES = ["pygame", "pynput"]  # required by Pad2Key
OS_FOLDERS = {"Windows": "Windows", "Linux": "Linux", "Darwin": "Macintosh"}  # platform.system() -> folder


def check_modules():
    missing = [m for m in MODULES if importlib.util.find_spec(m) is None]
    if missing:
        print(f"Installing missing modules: {', '.join(missing)}")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", *missing])
        except subprocess.CalledProcessError:
            sys.exit(f"Installation failed. Install manually (or use a virtual environment): pip install {' '.join(missing)}")


def keep_only(folder):  # delete the Flash Player folders of the other OS
    for name in OS_FOLDERS.values():
        if name != folder:
            shutil.rmtree(FLASH / name, ignore_errors=True)


def flash_player():
    systeme = platform.system()#OS choice
    if systeme not in OS_FOLDERS:
        sys.exit(f"Unsupported OS : {systeme}")
    keep_only(OS_FOLDERS[systeme])
    if systeme == "Windows":
        return FLASH / "Windows" / "flashplayer_32_sa.exe"
    if systeme == "Linux":
        dossier = FLASH / "Linux"
        exe = dossier / "flashplayer"
        if not exe.exists():  # .tar.gz decompression
            with tarfile.open(dossier / "flash_player_sa_linux.x86_64.tar.gz") as t:
                t.extractall(dossier)
            exe.chmod(0o755)
        return exe
    sys.exit("macOS : please open flashplayer_32_sa.dmg once - then adapt flash_player().")


check_modules()
player = flash_player()
if not player.exists() or not SWF.exists():
    sys.exit(f"File not found : {player if not player.exists() else SWF}")

pad = subprocess.Popen([sys.executable, str(PAD2KEY)])
try:
    subprocess.run([str(player), str(SWF)])
finally:
    pad.terminate()
