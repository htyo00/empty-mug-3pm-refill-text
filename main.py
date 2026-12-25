import os

TEXT = (
    "3pm. I'm empty. You've yawned into me twice hoping I'd refill "
    "myself—I checked, I can't. Coffee, please, before your forehead hits "
    "the keyboard."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
