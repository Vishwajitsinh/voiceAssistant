# voice_loop.py
import subprocess, os, sys

ROOT = os.path.dirname(__file__)
AUDIO_IN = os.path.join(ROOT, "..", "audio", "in.wav")

def run(cmd):
    return subprocess.check_output(cmd).decode().strip()

print("Listening for 4 seconds...")
subprocess.run(["termux-microphone-record", "-f", AUDIO_IN, "-l", "4"])  # on device
subprocess.run(["termux-microphone-record", "-q"])
text = run(["python", os.path.join(ROOT, "asr_transcribe.py"), AUDIO_IN])
print("ASR ->", text)

reply = run(["python", os.path.join(ROOT, "local_llm.py"), text])
print("LLM ->", reply)

# Try to speak via script; fallback to termux-tts-speak
try:
    subprocess.run(["python", os.path.join(ROOT, "speak_xtts.py"), reply])
except Exception:
    subprocess.run(["termux-tts-speak", reply])
