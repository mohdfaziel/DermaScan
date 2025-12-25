"""
DermaScan - EfficientNetB0 Evaluation Script (FINAL UPDATED VERSION)
Fully compatible with:
✓ Merged Dataset
✓ Balanced Dataset
✓ train/val/test structure
✓ Timestamped model + history files
✓ EfficientNetB0 preprocessing
"""

import os
import json
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import (
    confusion_matrix, classification_report, roc_curve, auc,
    precision_recall_fscore_support, accuracy_score
)
from sklearn.preprocessing import label_binarize
from itertools import cycle

import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications.efficientnet import preprocess_input

import warnings
warnings.filterwarnings('ignore')

# ================================================================
# CONFIGURATION - UPDATE THESE TWO ONLY
# ================================================================
MODEL_PATH = './models/efficientnet_model_2025-11-25_16-50-20.h5'     # <-- YOUR NEW MODEL (.h5)
HISTORY_PATH = './models/training_history_2025-11-25_16-50-20.json'   # <-- YOUR NEW HISTORY (.json)

CLASS_NAMES_PATH = './models/class_names.json'

TEST_PATH = '../dataset_final/test'
TRAIN_PATH = '../dataset_final/train'
VAL_PATH = '../dataset_final/val'

OUTPUT_DIR = './evaluation_results_efficientnet'
IMAGE_SIZE = 224
BATCH_SIZE = 32

# ================================================================
# HEADER
# ================================================================
print("=" * 80)
print("🔥 DermaScan - EfficientNetB0 Evaluation & Visualization")
print("=" * 80)

# ================================================================
# LOAD MODEL
# ================================================================
print("\n📂 Loading model...")
model = tf.keras.models.load_model(MODEL_PATH)
print("✓ Model loaded")

# ================================================================
# LOAD CLASS NAMES
# ================================================================
print("\n📂 Loading class names...")
with open(CLASS_NAMES_PATH, "r") as f:
    class_names = json.load(f)
num_classes = len(class_names)
print(f"✓ Loaded {num_classes} class names")

# ================================================================
# LOAD TRAINING HISTORY
# ================================================================
print("\n📂 Loading training history...")
with open(HISTORY_PATH, "r") as f:
    history = json.load(f)
print("✓ Training history loaded")

# ================================================================
# PREPARE TEST DATA
# ================================================================
print("\n📊 Preparing test generator...")

test_datagen = ImageDataGenerator(
    preprocessing_function=preprocess_input
)

test_generator = test_datagen.flow_from_directory(
    TEST_PATH,
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False
)

print(f"✓ Test samples: {test_generator.samples}")

# ================================================================
# PREDICTIONS
# ================================================================
print("\n🔮 Predicting...")
y_pred_probs = model.predict(test_generator, verbose=1)
y_pred = np.argmax(y_pred_probs, axis=1)
y_true = test_generator.classes

print("✓ Predictions complete")

# ================================================================
# CHECK CLASS ORDER (IMPORTANT)
# ================================================================
gen_order = list(test_generator.class_indices.keys())

print("\n🔎 Validating class-name order...")
if gen_order != class_names:
    print("❌ Class ordering mismatch detected!")
    print("Generator:", gen_order)
    print("JSON:     ", class_names)
    exit("Fix class_names.json to match generator ordering.")
else:
    print("✓ Class order is correct")

# ================================================================
# CREATE OUTPUT DIRECTORY
# ================================================================
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ================================================================
# CONFUSION MATRIX
# ================================================================
print("\n📌 Generating Confusion Matrix...")

cm = confusion_matrix(y_true, y_pred)

fig, axes = plt.subplots(1, 2, figsize=(26, 12))

# RAW CM
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=class_names, yticklabels=class_names, ax=axes[0])
axes[0].set_title("Confusion Matrix (Raw)")

# NORMALIZED CM
cm_norm = cm.astype(float) / cm.sum(axis=1)[:, None]
sns.heatmap(cm_norm, annot=True, fmt=".2f", cmap="Greens",
            xticklabels=class_names, yticklabels=class_names, ax=axes[1])
axes[1].set_title("Confusion Matrix (Normalized)")

plt.savefig(f"{OUTPUT_DIR}/1_confusion_matrix.png", dpi=300, bbox_inches='tight')
plt.close()

# ================================================================
# ROC CURVES
# ================================================================
print("\n📌 Generating ROC Curves...")

y_true_bin = label_binarize(y_true, classes=list(range(num_classes)))
fpr, tpr, roc_auc = {}, {}, {}

for i in range(num_classes):
    fpr[i], tpr[i], _ = roc_curve(y_true_bin[:, i], y_pred_probs[:, i])
    roc_auc[i] = auc(fpr[i], tpr[i])

plt.figure(figsize=(18, 14))
colors = cycle(plt.cm.tab20.colors)

for i, color in zip(range(num_classes), colors):
    plt.plot(fpr[i], tpr[i], color=color, lw=2,
             label=f"{class_names[i]} (AUC={roc_auc[i]:.2f})")

plt.plot([0, 1], [0, 1], "k--")
plt.title("ROC Curves (All Classes)")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend(loc="center left", bbox_to_anchor=(1, 0.5))

plt.savefig(f"{OUTPUT_DIR}/2_roc_curves.png", dpi=300, bbox_inches='tight')
plt.close()

# ================================================================
# ACCURACY & LOSS CURVES
# ================================================================
print("\n📌 Plotting Accuracy/Loss Curves...")

epochs_range = range(1, len(history["accuracy"]) + 1)

# ACCURACY
plt.figure(figsize=(10, 6))
plt.plot(epochs_range, history["accuracy"], "b-o", label="Training Accuracy")
plt.plot(epochs_range, history["val_accuracy"], "r-s", label="Validation Accuracy")
plt.title("Accuracy Curve")
plt.legend()
plt.savefig(f"{OUTPUT_DIR}/3_accuracy_curve.png", dpi=300)
plt.close()

# LOSS
plt.figure(figsize=(10, 6))
plt.plot(epochs_range, history["loss"], "b-o", label="Training Loss")
plt.plot(epochs_range, history["val_loss"], "r-s", label="Validation Loss")
plt.title("Loss Curve")
plt.legend()
plt.savefig(f"{OUTPUT_DIR}/4_loss_curve.png", dpi=300)
plt.close()

# ================================================================
# CLASS-WISE METRICS
# ================================================================
print("\n📌 Computing class-wise metrics...")

precision, recall, f1, support = precision_recall_fscore_support(y_true, y_pred)

macro_f1 = np.mean(f1)
overall_accuracy = accuracy_score(y_true, y_pred)

print("\n📊 Classification Report:")
print(classification_report(y_true, y_pred, target_names=class_names))

# ================================================================
# SAVE SUMMARY
# ================================================================
with open(f"{OUTPUT_DIR}/evaluation_report.txt", "w") as f:
    f.write("DermaScan - EfficientNetB0 Evaluation Report\n")
    f.write("=" * 60 + "\n\n")
    f.write(f"Overall Accuracy: {overall_accuracy:.4f}\n")
    f.write(f"Macro F1 Score:   {macro_f1:.4f}\n\n")

print("\n🎉 Evaluation Complete!")
print(f"📁 Results saved in: {OUTPUT_DIR}/")
 