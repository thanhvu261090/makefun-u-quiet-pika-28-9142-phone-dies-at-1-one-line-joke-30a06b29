import os

# Gate (kit RULES.txt): entry.txt must be UTF-8, exactly one line, 1-140 chars,
# a joke about a phone dying at 1% battery.
ENTRY = "My phone at 1% clings to life longer than my New Year's resolutions \u2014 then dies the second I open Maps."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
