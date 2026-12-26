import os
from pathlib import Path


entry_path = Path(__file__).with_name("entry.txt")
line = entry_path.read_text(encoding="utf-8").splitlines()
assert len(line) == 1
entry = line[0]
assert 1 <= len(entry) <= 200

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
print(len(entry))
