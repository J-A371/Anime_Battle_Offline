import importlib.util
import platform
import subprocess
import sys
import tarfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent
SWF = RACINE / "game.swf"
PAD2KEY = RACINE / "Pad2Key" / "Pad2Key.py"
FLASH = RACINE / "Adobe-Flash-Player-Debug-Downloads-Archive"


def ensure_pygame():
    """Check that pygame is available, install it with pip if not."""
    if importlib.util.find_spec("pygame") is not None:
        return
    print("pygame not found - installing it...")
    base = [sys.executable, "-m", "pip", "install", "pygame"]
    # 1st try: user install (works on most systems, no root needed)
    result = subprocess.run(base + ["--user"])
    if result.returncode != 0:
        # pip may be missing, or the environment may be "externally managed" (Debian 12+)
        if platform.system() == "Linux":
            sys.exit(
                "Automatic installation of pygame failed.\n"
                "On Debian/Ubuntu, install it with:\n"
                "    sudo apt install python3-pygame\n"
                "(or: sudo apt install python3-pip, then run this script again)"
            )
        sys.exit("Automatic installation of pygame failed. Run: pip install pygame")
    importlib.invalidate_caches()
    if importlib.util.find_spec("pygame") is None:
        sys.exit("pygame was installed but cannot be imported. Run this script again.")
    print("pygame installed.")


def flash_player():
    systeme = platform.system()#OS choice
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


ensure_pygame()

player = flash_player()
if not player.exists() or not SWF.exists():
    sys.exit(f"File not found : {player if not player.exists() else SWF}")

pad = subprocess.Popen([sys.executable, str(PAD2KEY)])
try:
    subprocess.run([str(player), str(SWF)])
finally:
    pad.terminate()
