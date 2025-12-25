import os

TRAIN_DIR = "../dataset/train"
TEST_DIR = "../dataset/test"

def count_images(path):
    if not os.path.exists(path):
        raise Exception(f"Path does not exist: {path}")

    counts = {}
    for cls in os.listdir(path):
        folder = os.path.join(path, cls)
        if os.path.isdir(folder):
            counts[cls] = len(os.listdir(folder))
    return counts

print("📁 Checking dataset paths...")
print("Train Path:", TRAIN_DIR)
print("Test Path:", TEST_DIR)

train_counts = count_images(TRAIN_DIR)
test_counts = count_images(TEST_DIR)

print("📊 Train Distribution:")
for cls, count in train_counts.items():
    print(f"{cls}: {count}")

print("\n📊 Test Distribution:")
for cls, count in test_counts.items():
    print(f"{cls}: {count}")
