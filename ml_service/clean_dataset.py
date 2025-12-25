import os
from PIL import Image
import shutil

RAW = "../dataset"      # original dataset
CLEAN = "../dataset_clean"  # cleaned output

os.makedirs(CLEAN, exist_ok=True)

def is_valid_image(path):
    try:
        img = Image.open(path)
        img.verify()
        img = Image.open(path)
        if img.size[0] < 100 or img.size[1] < 100:
            return False
        return True
    except:
        return False

# Loop through train & test
for split in ["train", "test"]:
    split_src = os.path.join(RAW, split)
    split_dst = os.path.join(CLEAN, split)
    os.makedirs(split_dst, exist_ok=True)

    # Loop classes inside train/test
    for cls in os.listdir(split_src):
        cls_src = os.path.join(split_src, cls)
        cls_dst = os.path.join(split_dst, cls)
        os.makedirs(cls_dst, exist_ok=True)

        # Clean each image inside class
        for img in os.listdir(cls_src):
            img_path = os.path.join(cls_src, img)

            if is_valid_image(img_path):
                shutil.copy(img_path, cls_dst)

print("✔ Cleaning Complete! Cleaned dataset saved in dataset_clean/")
