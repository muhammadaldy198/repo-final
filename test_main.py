import pathlib
import subprocess
import sys

target = pathlib.Path("/output/entry.txt")
if target.exists():
    target.unlink()
run = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
assert run.returncode == 0, run.stderr
text = target.read_text(encoding="utf-8")
assert 1 <= len(text) <= 140
assert "\n" not in text
assert text.endswith("attention.")
assert text == text.strip()
print("TEST_MAIN_PASS chars=" + str(len(text)))
