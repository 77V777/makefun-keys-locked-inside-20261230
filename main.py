import os
TEXT = 'In our defense, we were napping in your coat pocket when the latch clicked, and by the time we woke up the groceries were melting and you were doing the doorbell solo.'
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)
