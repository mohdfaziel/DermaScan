"""
DermaScan - Comprehensive Model Evaluation and Visualization
Generates complete analysis including confusion matrix, ROC curves, training curves, and metrics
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
from tensorflow import keras
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import warnings
warnings.filterwarnings('ignore')

# Set style for better-looking plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Configuration
MODEL_PATH = './models/efficientnet_skin_model.h5'
CLASS_NAMES_PATH = './models/class_names.json'
HISTORY_PATH = './models/training_history.json'
TEST_PATH = '../dataset/test'
TRAIN_PATH = '../dataset/train'
OUTPUT_DIR = './evaluation_results_efficientnet'
IMAGE_SIZE = 224
BATCH_SIZE = 32

print("=" * 80)
print("DermaScan - Comprehensive Model Evaluation")
print("=" * 80)

# Create output directory
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load model
print("\n📂 Loading model...")
model = keras.models.load_model(MODEL_PATH)
print(f"✓ Model loaded from: {MODEL_PATH}")

# Load class names
print("\n📂 Loading class names...")
with open(CLASS_NAMES_PATH, 'r') as f:
    class_names = json.load(f)
num_classes = len(class_names)
print(f"✓ {num_classes} classes loaded")

# Load training history
print("\n📂 Loading training history...")
with open(HISTORY_PATH, 'r') as f:
    history = json.load(f)
print("✓ Training history loaded")

# Prepare test data
print("\n📊 Preparing test data...")
test_datagen = ImageDataGenerator(rescale=1./255)
test_generator = test_datagen.flow_from_directory(
    TEST_PATH,
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)
print(f"✓ Test data loaded: {test_generator.samples} samples")

# Get predictions
print("\n🔮 Generating predictions...")
y_pred_probs = model.predict(test_generator, verbose=1)
y_pred = np.argmax(y_pred_probs, axis=1)
y_true = test_generator.classes
print("✓ Predictions generated")

# Get class distribution from training data
print("\n📊 Analyzing class distribution...")
train_datagen = ImageDataGenerator(rescale=1./255)
train_generator = train_datagen.flow_from_directory(
    TRAIN_PATH,
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)

class_counts = {}
for class_name in class_names:
    train_count = len(os.listdir(os.path.join(TRAIN_PATH, class_name)))
    test_count = len(os.listdir(os.path.join(TEST_PATH, class_name)))
    class_counts[class_name] = {'train': train_count, 'test': test_count}

print("=" * 80)
print("\n🎨 GENERATING VISUALIZATIONS\n")
print("=" * 80)

# ============================================================================
# 1. CONFUSION MATRIX
# ============================================================================
print("\n📌 1. Creating Confusion Matrix...")

fig, axes = plt.subplots(1, 2, figsize=(24, 10))

# Raw counts
cm = confusion_matrix(y_true, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=class_names, 
            yticklabels=class_names, ax=axes[0], cbar_kws={'label': 'Count'})
axes[0].set_title('Confusion Matrix (Raw Counts)', fontsize=16, fontweight='bold')
axes[0].set_ylabel('True Label', fontsize=12)
axes[0].set_xlabel('Predicted Label', fontsize=12)
axes[0].tick_params(axis='x', rotation=90)
axes[0].tick_params(axis='y', rotation=0)

# Normalized
cm_normalized = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]
sns.heatmap(cm_normalized, annot=True, fmt='.2f', cmap='Greens', 
            xticklabels=class_names, yticklabels=class_names, ax=axes[1],
            cbar_kws={'label': 'Proportion'})
axes[1].set_title('Confusion Matrix (Normalized)', fontsize=16, fontweight='bold')
axes[1].set_ylabel('True Label', fontsize=12)
axes[1].set_xlabel('Predicted Label', fontsize=12)
axes[1].tick_params(axis='x', rotation=90)
axes[1].tick_params(axis='y', rotation=0)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, '1_confusion_matrix.png'), dpi=300, bbox_inches='tight')
print(f"✓ Saved: {OUTPUT_DIR}/1_confusion_matrix.png")
plt.close()

# ============================================================================
# 2. ROC CURVE (One-vs-Rest for Multiclass)
# ============================================================================
print("\n📌 2. Creating ROC Curves...")

# Binarize the labels for multiclass ROC
y_true_bin = label_binarize(y_true, classes=range(num_classes))

# Compute ROC curve and AUC for each class
fpr = dict()
tpr = dict()
roc_auc = dict()

for i in range(num_classes):
    fpr[i], tpr[i], _ = roc_curve(y_true_bin[:, i], y_pred_probs[:, i])
    roc_auc[i] = auc(fpr[i], tpr[i])

# Plot ROC curves
fig, ax = plt.subplots(figsize=(16, 12))
colors = cycle(plt.cm.tab20.colors)

for i, color in zip(range(num_classes), colors):
    ax.plot(fpr[i], tpr[i], color=color, lw=2,
            label=f'{class_names[i]} (AUC = {roc_auc[i]:.2f})')

ax.plot([0, 1], [0, 1], 'k--', lw=2, label='Random Classifier')
ax.set_xlim([0.0, 1.0])
ax.set_ylim([0.0, 1.05])
ax.set_xlabel('False Positive Rate', fontsize=14)
ax.set_ylabel('True Positive Rate', fontsize=14)
ax.set_title('ROC Curves - One-vs-Rest (All Classes)', fontsize=16, fontweight='bold')
ax.legend(loc='center left', bbox_to_anchor=(1, 0.5), fontsize=10)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, '2_roc_curves.png'), dpi=300, bbox_inches='tight')
print(f"✓ Saved: {OUTPUT_DIR}/2_roc_curves.png")
plt.close()

# ============================================================================
# 3. TRAINING ACCURACY CURVE
# ============================================================================
print("\n📌 3. Creating Training Accuracy Curve...")

fig, ax = plt.subplots(figsize=(12, 6))
epochs_range = range(1, len(history['accuracy']) + 1)

ax.plot(epochs_range, history['accuracy'], 'b-o', label='Training Accuracy', linewidth=2)
ax.plot(epochs_range, history['val_accuracy'], 'r-s', label='Validation Accuracy', linewidth=2)
ax.set_xlabel('Epoch', fontsize=14)
ax.set_ylabel('Accuracy', fontsize=14)
ax.set_title('Training vs Validation Accuracy', fontsize=16, fontweight='bold')
ax.legend(fontsize=12)
ax.grid(True, alpha=0.3)
ax.set_xticks(epochs_range)

# Add value annotations for last epoch
last_train_acc = history['accuracy'][-1]
last_val_acc = history['val_accuracy'][-1]
ax.annotate(f'{last_train_acc:.4f}', 
            xy=(len(epochs_range), last_train_acc),
            xytext=(10, 10), textcoords='offset points',
            fontsize=10, color='blue')
ax.annotate(f'{last_val_acc:.4f}', 
            xy=(len(epochs_range), last_val_acc),
            xytext=(10, -15), textcoords='offset points',
            fontsize=10, color='red')

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, '3_accuracy_curve.png'), dpi=300, bbox_inches='tight')
print(f"✓ Saved: {OUTPUT_DIR}/3_accuracy_curve.png")
plt.close()

# ============================================================================
# 4. TRAINING LOSS CURVE
# ============================================================================
print("\n📌 4. Creating Training Loss Curve...")

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(epochs_range, history['loss'], 'b-o', label='Training Loss', linewidth=2)
ax.plot(epochs_range, history['val_loss'], 'r-s', label='Validation Loss', linewidth=2)
ax.set_xlabel('Epoch', fontsize=14)
ax.set_ylabel('Loss', fontsize=14)
ax.set_title('Training vs Validation Loss', fontsize=16, fontweight='bold')
ax.legend(fontsize=12)
ax.grid(True, alpha=0.3)
ax.set_xticks(epochs_range)

# Add value annotations for last epoch
last_train_loss = history['loss'][-1]
last_val_loss = history['val_loss'][-1]
ax.annotate(f'{last_train_loss:.4f}', 
            xy=(len(epochs_range), last_train_loss),
            xytext=(10, 10), textcoords='offset points',
            fontsize=10, color='blue')
ax.annotate(f'{last_val_loss:.4f}', 
            xy=(len(epochs_range), last_val_loss),
            xytext=(10, -15), textcoords='offset points',
            fontsize=10, color='red')

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, '4_loss_curve.png'), dpi=300, bbox_inches='tight')
print(f"✓ Saved: {OUTPUT_DIR}/4_loss_curve.png")
plt.close()

# ============================================================================
# 5. CLASS-WISE METRICS TABLE
# ============================================================================
print("\n📌 5. Generating Class-Wise Metrics...")

# Get precision, recall, f1-score, support
precision, recall, f1, support = precision_recall_fscore_support(y_true, y_pred)

# Create metrics table
fig, ax = plt.subplots(figsize=(14, max(8, num_classes * 0.4)))
ax.axis('tight')
ax.axis('off')

# Prepare data
table_data = []
for i in range(num_classes):
    table_data.append([
        class_names[i],
        f'{precision[i]:.4f}',
        f'{recall[i]:.4f}',
        f'{f1[i]:.4f}',
        f'{support[i]}'
    ])

# Add macro and weighted averages
macro_precision = np.mean(precision)
macro_recall = np.mean(recall)
macro_f1 = np.mean(f1)
weighted_precision = np.average(precision, weights=support)
weighted_recall = np.average(recall, weights=support)
weighted_f1 = np.average(f1, weights=support)

table_data.append(['', '', '', '', ''])  # Empty row
table_data.append([
    'Macro Average',
    f'{macro_precision:.4f}',
    f'{macro_recall:.4f}',
    f'{macro_f1:.4f}',
    f'{np.sum(support)}'
])
table_data.append([
    'Weighted Average',
    f'{weighted_precision:.4f}',
    f'{weighted_recall:.4f}',
    f'{weighted_f1:.4f}',
    f'{np.sum(support)}'
])

table = ax.table(cellText=table_data,
                colLabels=['Class', 'Precision', 'Recall', 'F1-Score', 'Support'],
                cellLoc='left',
                loc='center',
                colWidths=[0.4, 0.15, 0.15, 0.15, 0.15])

table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1, 2)

# Style header
for i in range(5):
    table[(0, i)].set_facecolor('#4CAF50')
    table[(0, i)].set_text_props(weight='bold', color='white')

# Style macro/weighted rows
for i in range(5):
    table[(len(table_data) - 1, i)].set_facecolor('#FFF9C4')
    table[(len(table_data) - 2, i)].set_facecolor('#FFF9C4')

plt.title('Class-Wise Performance Metrics', fontsize=16, fontweight='bold', pad=20)
plt.savefig(os.path.join(OUTPUT_DIR, '5_metrics_table.png'), dpi=300, bbox_inches='tight')
print(f"✓ Saved: {OUTPUT_DIR}/5_metrics_table.png")
plt.close()

# Print classification report
print("\n📊 Classification Report:")
print("=" * 80)
print(classification_report(y_true, y_pred, target_names=class_names, digits=4))

# ============================================================================
# 6. BAR CHART OF CLASS DISTRIBUTION
# ============================================================================
print("\n📌 6. Creating Class Distribution Chart...")

fig, axes = plt.subplots(2, 1, figsize=(16, 12))

# Training distribution
train_counts = [class_counts[name]['train'] for name in class_names]
bars1 = axes[0].bar(range(len(class_names)), train_counts, color='skyblue', edgecolor='navy')
axes[0].set_xlabel('Disease Class', fontsize=12)
axes[0].set_ylabel('Number of Images', fontsize=12)
axes[0].set_title('Training Dataset - Class Distribution', fontsize=14, fontweight='bold')
axes[0].set_xticks(range(len(class_names)))
axes[0].set_xticklabels(class_names, rotation=90, ha='right')
axes[0].grid(axis='y', alpha=0.3)

# Add count labels on bars
for i, bar in enumerate(bars1):
    height = bar.get_height()
    axes[0].text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontsize=9)

# Test distribution
test_counts = [class_counts[name]['test'] for name in class_names]
bars2 = axes[1].bar(range(len(class_names)), test_counts, color='lightcoral', edgecolor='darkred')
axes[1].set_xlabel('Disease Class', fontsize=12)
axes[1].set_ylabel('Number of Images', fontsize=12)
axes[1].set_title('Test Dataset - Class Distribution', fontsize=14, fontweight='bold')
axes[1].set_xticks(range(len(class_names)))
axes[1].set_xticklabels(class_names, rotation=90, ha='right')
axes[1].grid(axis='y', alpha=0.3)

# Add count labels on bars
for i, bar in enumerate(bars2):
    height = bar.get_height()
    axes[1].text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, '6_class_distribution.png'), dpi=300, bbox_inches='tight')
print(f"✓ Saved: {OUTPUT_DIR}/6_class_distribution.png")
plt.close()

# ============================================================================
# 7. SUMMARY TABLE OF OVERALL MODEL PERFORMANCE
# ============================================================================
print("\n📌 7. Creating Overall Performance Summary...")

overall_accuracy = accuracy_score(y_true, y_pred)

fig, ax = plt.subplots(figsize=(10, 6))
ax.axis('tight')
ax.axis('off')

summary_data = [
    ['Overall Accuracy', f'{overall_accuracy:.4f}', f'{overall_accuracy*100:.2f}%'],
    ['Macro Precision', f'{macro_precision:.4f}', f'{macro_precision*100:.2f}%'],
    ['Macro Recall', f'{macro_recall:.4f}', f'{macro_recall*100:.2f}%'],
    ['Macro F1-Score', f'{macro_f1:.4f}', f'{macro_f1*100:.2f}%'],
    ['', '', ''],
    ['Weighted Precision', f'{weighted_precision:.4f}', f'{weighted_precision*100:.2f}%'],
    ['Weighted Recall', f'{weighted_recall:.4f}', f'{weighted_recall*100:.2f}%'],
    ['Weighted F1-Score', f'{weighted_f1:.4f}', f'{weighted_f1*100:.2f}%'],
    ['', '', ''],
    ['Total Test Samples', f'{len(y_true)}', ''],
    ['Number of Classes', f'{num_classes}', ''],
    ['Total Training Samples', f'{train_generator.samples}', ''],
]

table = ax.table(cellText=summary_data,
                colLabels=['Metric', 'Value', 'Percentage'],
                cellLoc='center',
                loc='center',
                colWidths=[0.5, 0.25, 0.25])

table.auto_set_font_size(False)
table.set_fontsize(12)
table.scale(1, 2.5)

# Style header
for i in range(3):
    table[(0, i)].set_facecolor('#2196F3')
    table[(0, i)].set_text_props(weight='bold', color='white', size=14)

# Style key metrics
for row_idx in [1, 2, 3, 4]:
    for col_idx in range(3):
        table[(row_idx, col_idx)].set_facecolor('#E3F2FD')

plt.title('Overall Model Performance Summary', fontsize=18, fontweight='bold', pad=20)
plt.savefig(os.path.join(OUTPUT_DIR, '7_performance_summary.png'), dpi=300, bbox_inches='tight')
print(f"✓ Saved: {OUTPUT_DIR}/7_performance_summary.png")
plt.close()

# ============================================================================
# SAVE NUMERICAL RESULTS TO TEXT FILE
# ============================================================================
print("\n📝 Saving detailed results to text file...")

with open(os.path.join(OUTPUT_DIR, 'evaluation_report.txt'), 'w') as f:
    f.write("=" * 80 + "\n")
    f.write("DermaScan - Model Evaluation Report\n")
    f.write("=" * 80 + "\n\n")
    
    f.write("OVERALL PERFORMANCE\n")
    f.write("-" * 80 + "\n")
    f.write(f"Overall Accuracy:      {overall_accuracy:.4f} ({overall_accuracy*100:.2f}%)\n")
    f.write(f"Macro Precision:       {macro_precision:.4f} ({macro_precision*100:.2f}%)\n")
    f.write(f"Macro Recall:          {macro_recall:.4f} ({macro_recall*100:.2f}%)\n")
    f.write(f"Macro F1-Score:        {macro_f1:.4f} ({macro_f1*100:.2f}%)\n")
    f.write(f"Weighted Precision:    {weighted_precision:.4f} ({weighted_precision*100:.2f}%)\n")
    f.write(f"Weighted Recall:       {weighted_recall:.4f} ({weighted_recall*100:.2f}%)\n")
    f.write(f"Weighted F1-Score:     {weighted_f1:.4f} ({weighted_f1*100:.2f}%)\n\n")
    
    f.write("DATASET INFORMATION\n")
    f.write("-" * 80 + "\n")
    f.write(f"Number of Classes:     {num_classes}\n")
    f.write(f"Training Samples:      {train_generator.samples}\n")
    f.write(f"Test Samples:          {len(y_true)}\n")
    f.write(f"Image Size:            {IMAGE_SIZE}x{IMAGE_SIZE}\n\n")
    
    f.write("TRAINING HISTORY\n")
    f.write("-" * 80 + "\n")
    f.write(f"Total Epochs:          {len(history['accuracy'])}\n")
    f.write(f"Final Train Accuracy:  {history['accuracy'][-1]:.4f}\n")
    f.write(f"Final Val Accuracy:    {history['val_accuracy'][-1]:.4f}\n")
    f.write(f"Final Train Loss:      {history['loss'][-1]:.4f}\n")
    f.write(f"Final Val Loss:        {history['val_loss'][-1]:.4f}\n")
    f.write(f"Best Val Accuracy:     {max(history['val_accuracy']):.4f}\n")
    f.write(f"Best Val Loss:         {min(history['val_loss']):.4f}\n\n")
    
    f.write("CLASS-WISE METRICS\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Class':<45} {'Precision':<12} {'Recall':<12} {'F1-Score':<12} {'Support':<10}\n")
    f.write("-" * 80 + "\n")
    for i in range(num_classes):
        f.write(f"{class_names[i]:<45} {precision[i]:<12.4f} {recall[i]:<12.4f} {f1[i]:<12.4f} {support[i]:<10}\n")
    
    f.write("\n" + "=" * 80 + "\n")
    f.write("CLASSIFICATION REPORT\n")
    f.write("=" * 80 + "\n\n")
    f.write(classification_report(y_true, y_pred, target_names=class_names, digits=4))
    
    f.write("\n" + "=" * 80 + "\n")
    f.write("ROC AUC SCORES (One-vs-Rest)\n")
    f.write("=" * 80 + "\n")
    for i in range(num_classes):
        f.write(f"{class_names[i]:<50} AUC = {roc_auc[i]:.4f}\n")
    f.write(f"\nMean AUC: {np.mean(list(roc_auc.values())):.4f}\n")

print(f"✓ Saved: {OUTPUT_DIR}/evaluation_report.txt")

# ============================================================================
# FINAL SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("✅ EVALUATION COMPLETE!")
print("=" * 80)
print(f"\n📊 All visualizations and reports saved to: {OUTPUT_DIR}/")
print("\nGenerated files:")
print("  1. 1_confusion_matrix.png")
print("  2. 2_roc_curves.png")
print("  3. 3_accuracy_curve.png")
print("  4. 4_loss_curve.png")
print("  5. 5_metrics_table.png")
print("  6. 6_class_distribution.png")
print("  7. 7_performance_summary.png")
print("  8. evaluation_report.txt")
print("\n" + "=" * 80)
print(f"\n📈 Quick Summary:")
print(f"  • Overall Accuracy: {overall_accuracy*100:.2f}%")
print(f"  • Macro F1-Score: {macro_f1*100:.2f}%")
print(f"  • Number of Classes: {num_classes}")
print(f"  • Test Samples: {len(y_true)}")
print("=" * 80)
