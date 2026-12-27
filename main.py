import os

TEXT = "Noel Coward: terrified of heights, allergic to tinsel, but he brought a ladder, a thermos, and refuses to let Christmas die on his watch."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
