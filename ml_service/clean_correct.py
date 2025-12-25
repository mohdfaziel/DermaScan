import os
import shutil
from sklearn.model_selection import train_test_split

SRC = "../dataset_balanced"          # balanced dataset
OUT = "../dataset_final"                   # final dataset for training

TRAIN_SRC = os.path.join(SRC, "train")
TEST_SRC = os.path.join(SRC, "test")

TRAIN_DST = os.path.join(OUT, "train")
VAL_DST = os.path.join(OUT, "val")
TEST_DST = os.path.join(OUT, "test")

# Create output folders
os.makedirs(TRAIN_DST, exist_ok=True)
os.makedirs(VAL_DST, exist_ok=True)
os.makedirs(TEST_DST, exist_ok=True)

# -----------------------------------------------------------
# 1️⃣ Copy TEST set AS-IS
# -----------------------------------------------------------
print("📁 Copying TEST set...")

for cls in os.listdir(TEST_SRC):
    src_cls = os.path.join(TEST_SRC, cls)
    dst_cls = os.path.join(TEST_DST, cls)
    os.makedirs(dst_cls, exist_ok=True)

    for img in os.listdir(src_cls):
        shutil.copy(os.path.join(src_cls, img), os.path.join(dst_cls, img))

print("✓ Test set copied")

# -----------------------------------------------------------
# 2️⃣ Split TRAIN into TRAIN + VAL
# -----------------------------------------------------------
print("\n📁 Splitting TRAIN → TRAIN + VAL ...")

for cls in os.listdir(TRAIN_SRC):
    src_cls = os.path.join(TRAIN_SRC, cls)
    
    imgs = os.listdir(src_cls)

    # 10% validation split
    train_imgs, val_imgs = train_test_split(
        imgs, test_size=0.10, random_state=42
    )

    # Make class folders
    train_cls = os.path.join(TRAIN_DST, cls)
    val_cls = os.path.join(VAL_DST, cls)
    os.makedirs(train_cls, exist_ok=True)
    os.makedirs(val_cls, exist_ok=True)

    # Copy TRAIN images
    for img in train_imgs:
        shutil.copy(os.path.join(src_cls, img), os.path.join(train_cls, img))

    # Copy VAL images
    for img in val_imgs:
        shutil.copy(os.path.join(src_cls, img), os.path.join(val_cls, img))

    print(f"Class '{cls}': train={len(train_imgs)}, val={len(val_imgs)}")

print("\n✔ Dataset split creation complete!")
print("Final structure saved to: ./dataset")
