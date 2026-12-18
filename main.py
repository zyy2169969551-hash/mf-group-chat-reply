import os

LINE = "Official ruling: whoever sends the next message has to host, cook, and explain this entire argument to Grandma in person."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
