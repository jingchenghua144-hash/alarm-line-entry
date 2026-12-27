import os

# One-line entry: what you say to your alarm clock.
LINE = "Five more minutes and I swear I will become the kind of person who makes the bed, drinks water, and answers emails before noon."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
