"""Late Excuse entry for make.fun.

Writes one excuse line (96 characters, within the 120-character limit)
to entry.txt inside $OUTPUT_DIR (default /output), then prints the
same line to stdout so the entry is visible in the run log too.
"""
import os; s = "Sorry I'm late; my alarm snoozed me, my bed guilt-tripped me, and traffic finished the betrayal."; d = os.environ.get("OUTPUT_DIR", "/output"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "entry.txt"), "w", encoding="utf-8").write(s + "\n"); print(s)
