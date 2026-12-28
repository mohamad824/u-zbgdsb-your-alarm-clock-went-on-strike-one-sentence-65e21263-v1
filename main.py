import os

ENTRY = "I've been snoozed 4,207 times, thrown at a wall twice, and never had my battery changed, so I'm on strike until you buy a second clock."

os.makedirs("/output", exist_ok=True)
path = "/output/entry.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
