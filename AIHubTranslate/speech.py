import os
import subprocess
import sys

voices = {"en": "Samantha", "zh-CN": "Tingting", "th": "Kanya"}
subprocess.run(["/usr/bin/say", "-v", voices[os.environ["target_lang"]]],
               input=sys.argv[1].encode(), check=True)
