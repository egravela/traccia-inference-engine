"""Installa o aggiorna il runtime llama.cpp di Unsloth Studio su Windows
quando i percorsi lunghi non sono abilitati (LongPathsEnabled = 0).

L'installer ufficiale (unsloth/studio/install_llama_prebuilt.py) estrae i
sorgenti di llama.cpp nella cartella temporanea, dove alcuni percorsi superano
i 260 caratteri e l'estrazione fallisce. Qui lo si esegue senza modifiche, ma
con la cartella temporanea indicata nella forma estesa di Windows, che non ha
quel limite. Non servono diritti di amministratore.

Uso:  python scripts/install_llama_runtime.py [opzioni dell'installer]
"""
import os
import subprocess
import sys
from pathlib import Path

BACKSLASH = chr(92)
EXTENDED_PREFIX = BACKSLASH * 2 + "?" + BACKSLASH

home = Path(os.environ["USERPROFILE"])
studio = Path(__file__).resolve().parent.parent / "unsloth" / "studio"
python = home / ".unsloth" / "studio" / "unsloth_studio" / "Scripts" / "python.exe"
install_dir = home / ".unsloth" / "llama.cpp"
tmp = home / ".unsloth" / "tmp"

if not python.is_file():
    sys.exit(f"Ambiente Python di Unsloth non trovato: {python}")

tmp.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
for name in ("TMPDIR", "TEMP", "TMP"):
    env[name] = EXTENDED_PREFIX + str(tmp)

try:
    code = subprocess.call(
        [
            str(python), str(studio / "install_llama_prebuilt.py"),
            "--install-dir", str(install_dir),
            "--llama-tag", "latest",
            "--published-repo", "unslothai/llama.cpp",
            *sys.argv[1:],
        ],
        cwd=str(studio),
        env=env,
    )
finally:
    try:
        tmp.rmdir()
    except OSError:
        pass
sys.exit(code)
