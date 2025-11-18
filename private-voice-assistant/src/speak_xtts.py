# speak_xtts.py
import sys, subprocess, shlex
text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Hello from local TTS"
# On Termux: use termux-tts-speak
try:
    subprocess.run(["termux-tts-speak", text], check=True)
except Exception:
    # fallback: use system say (mac) or print
    try:
        subprocess.run(["say", text])
    except Exception:
        print("TTS:", text)
