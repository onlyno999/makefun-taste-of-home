import os

# Revised: sharpen the trick, land the feeling last.
line = "Bloom the spices in hot oil for ten seconds before anything else touches the pan — that first sizzle is the kitchen saying home, arriving early."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
