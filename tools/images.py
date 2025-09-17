import os, random

def pick_random_image(folder="images") -> str:
    files = [f for f in os.listdir(folder) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
    if not files:
        return None
    return os.path.join(folder, random.choice(files))
