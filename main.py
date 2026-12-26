import os

ENTRY = "Whisk flour, buttermilk and one egg, rest 10 minutes, ladle onto a buttered pan, flip at the bubbles—golden, fluffy, syrup-ready."

assert "\n" not in ENTRY
assert len(ENTRY) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
