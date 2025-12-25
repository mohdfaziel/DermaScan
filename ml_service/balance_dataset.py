import os
import shutil
import random

SRC = "../dataset_merged"
DST = "../dataset_balanced"

TRAIN_SRC = os.path.join(SRC, "train")
TEST_SRC = os.path.join(SRC, "test")

TRAIN_DST = os.path.join(DST, "train")
TEST_DST = os.path.join(DST, "test")

os.makedirs(TRAIN_DST, exist_ok=True)
os.makedirs(TEST_DST, exist_ok=True)

# -------------------------------------------------------
# 1️⃣ Copy TEST set AS-IS (NEVER balance test set)
# -------------------------------------------------------
print("📁 Copying test set...")

for cls in os.listdir(TEST_SRC):
    src_cls = os.path.join(TEST_SRC, cls)
    dst_cls = os.path.join(TEST_DST, cls)

    os.makedirs(dst_cls, exist_ok=True)

    for img in os.listdir(src_cls):
        shutil.copy(
            os.path.join(src_cls, img),
            os.path.join(dst_cls, img)
        )

print("✓ Test set copied successfully!")

# -------------------------------------------------------
# 2️⃣ Balance only the TRAIN set
# -------------------------------------------------------
print("\n⚖ Balancing training set...")

TARGET_MIN = 800   # minimum samples per class

for cls in os.listdir(TRAIN_SRC):
    src_cls = os.path.join(TRAIN_SRC, cls)
    dst_cls = os.path.join(TRAIN_DST, cls)

    os.makedirs(dst_cls, exist_ok=True)

    imgs = os.listdir(src_cls)
    count = len(imgs)

    # Copy original images first
    for img in imgs:
        shutil.copy(
            os.path.join(src_cls, img),
            os.path.join(dst_cls, img)
        )

    # Balance class by duplicating images
    while len(os.listdir(dst_cls)) < TARGET_MIN:
        img = random.choice(imgs)
        new_name = f"copy_{len(os.listdir(dst_cls))}_{img}"
        shutil.copy(
            os.path.join(src_cls, img),
            os.path.join(dst_cls, new_name)
        )

    print(f"Class '{cls}': {count} → {len(os.listdir(dst_cls))} images")

print("\n✔ Training set balancing complete!")
print("✔ Final dataset saved to: dataset_balanced")
