from pathlib import Path

LINE = "Noel Coward: terrified of heights, allergic to tinsel, but he brought a ladder, a thermos, and refuses to let Christmas die on his watch."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
