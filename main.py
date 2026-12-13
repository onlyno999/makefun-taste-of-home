import os

# Revised: ten seconds of sizzle, then home arrives.
line = "Bloom the spices in hot oil for ten seconds and the kitchen instantly smells like someone who loves you got home first."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
