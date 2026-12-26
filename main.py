import os

TEXT = "Kevin, the Emergency Reindeer: no jingle, no antler shine, just a headlamp, a thermos and absolutely no fear of overtime."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
