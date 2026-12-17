import os

ENTRY = "Screenshot saved. Mom joins this chat in ten minutes, and she has already chosen whose side she's on."

try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    os.makedirs("./output", exist_ok=True)
    with open("./output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

print(ENTRY)
