import os

TEXT = "My temporary parser skipped malformed lines to keep imports alive; every skipped line was a refund, so the ignore is now our refund policy and fixing it would pay everyone at once."

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
