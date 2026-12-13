import os

# Revised: sharpen the trick and land the feeling in one line.
line = "Bloom the spices in hot oil for ten seconds before anything else touches the pan — that first breath of the kitchen is home, arriving early."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
