import platform
import subprocess
import sys
import tarfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent
SWF = RACINE / "game.swf"
PAD2KEY = RACINE / "Pad2Key" / "Pad2Key.py"
FLASH = RACINE / "Adobe-Flash-Player-Debug-Downloads-Archive"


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


player = flash_player()
if not player.exists() or not SWF.exists():
    sys.exit(f"File not found : {player if not player.exists() else SWF}")

pad = subprocess.Popen([sys.executable, str(PAD2KEY)])
try:
    subprocess.run([str(player), str(SWF)])
finally:
    pad.terminate()
