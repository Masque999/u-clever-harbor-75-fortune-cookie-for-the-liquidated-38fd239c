LINE = "You will meet a tall, dark stranger: your margin call. It arrives at dawn and leaves with your lunch money."

# The entry must be exactly one line of 1-160 characters and at most 20 words.
assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
assert len(LINE.split()) <= 20, f"line is {len(LINE.split())} words"
assert "\n" not in LINE

import os
assert LINE == LINE.strip(), "line must not have leading or trailing whitespace"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
with open(path, encoding="utf-8") as f:
    assert f.read() == LINE, "entry.txt does not match the line"
