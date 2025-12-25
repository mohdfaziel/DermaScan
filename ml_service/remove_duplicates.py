import os
import hashlib

DATASET_DIR = "./dataset"

def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()

def remove_duplicates(folder):
    hashes = {}
    removed = 0

    for root, _, files in os.walk(folder):
        for file in files:
            path = os.path.join(root, file)
            h = file_hash(path)

            if h in hashes:
                os.remove(path)
                removed += 1
            else:
                hashes[h] = path

    return removed


print("🗑 Removing duplicates...")

dup_train = remove_duplicates("./dataset/train")
dup_test = remove_duplicates("./dataset/test")

print(f"Removed duplicates in train: {dup_train}")
print(f"Removed duplicates in test: {dup_test}")
print("Done!")
