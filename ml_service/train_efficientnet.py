import os
import json
from datetime import datetime
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.utils.class_weight import compute_class_weight

# =======================================================
# CONFIGURATION
# =======================================================
DATASET_PATH = "../dataset_final"
TRAIN_PATH = "../dataset_final/train"
VAL_PATH = "../dataset_final/val"
TEST_PATH = "../dataset_final/test"

IMAGE_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 25
INITIAL_LR = 0.0008   # Slightly higher for faster convergence

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

MODEL_SAVE_PATH = f"./models/efficientnet_model_{timestamp}.h5"
HISTORY_SAVE_PATH = f"./models/training_history_{timestamp}.json"
CLASS_NAMES_PATH = "./models/class_names.json"

os.makedirs("./models", exist_ok=True)

# =======================================================
# CHECK DATASET STRUCTURE
# =======================================================
for path in [TRAIN_PATH, VAL_PATH, TEST_PATH]:
    if not os.path.exists(path):
        raise Exception(f"Missing folder: {path}")

print("📁 Dataset Loaded Successfully")
print("Train:", TRAIN_PATH)
print("Val:", VAL_PATH)
print("Test:", TEST_PATH)

# =======================================================
# DATA AUGMENTATION (Improved)
# =======================================================
train_datagen = ImageDataGenerator(
    preprocessing_function=tf.keras.applications.efficientnet.preprocess_input,
    rotation_range=35,
    width_shift_range=0.25,
    height_shift_range=0.25,
    shear_range=0.20,
    zoom_range=0.35,
    horizontal_flip=True,
    vertical_flip=True,
    brightness_range=[0.6, 1.4],
    fill_mode="nearest"
)

val_datagen = ImageDataGenerator(
    preprocessing_function=tf.keras.applications.efficientnet.preprocess_input
)

test_datagen = ImageDataGenerator(
    preprocessing_function=tf.keras.applications.efficientnet.preprocess_input
)

train_gen = train_datagen.flow_from_directory(
    TRAIN_PATH,
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=True
)

val_gen = val_datagen.flow_from_directory(
    VAL_PATH,
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False
)

test_gen = test_datagen.flow_from_directory(
    TEST_PATH,
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False
)

num_classes = len(train_gen.class_indices)
class_names = list(train_gen.class_indices.keys())

with open(CLASS_NAMES_PATH, "w") as f:
    json.dump(class_names, f)

print("\n📌 Classes:", class_names)

# =======================================================
# CLASS WEIGHTS
# =======================================================
class_weights = compute_class_weight(
    class_weight="balanced",
    classes=np.unique(train_gen.classes),
    y=train_gen.classes
)
class_weights = dict(enumerate(class_weights))
print("\n⚖ Class Weights Computed")

# =======================================================
# BUILD EFFICIENTNETB0
# =======================================================
base_model = tf.keras.applications.EfficientNetB0(
    include_top=False,
    weights="imagenet",
    input_shape=(IMAGE_SIZE, IMAGE_SIZE, 3)
)

base_model.trainable = False

model = keras.Sequential([
    base_model,
    keras.layers.GlobalAveragePooling2D(),
    keras.layers.BatchNormalization(),
    keras.layers.Dropout(0.5),

    keras.layers.Dense(384, activation="relu"),
    keras.layers.BatchNormalization(),
    keras.layers.Dropout(0.35),

    keras.layers.Dense(num_classes, activation="softmax")
])

model.compile(
    optimizer=keras.optimizers.Adam(INITIAL_LR),
    loss="categorical_crossentropy",
    metrics=["accuracy", keras.metrics.TopKCategoricalAccuracy(k=3)]
)

print(model.summary())

# =======================================================
# CALLBACKS
# =======================================================
callbacks = [
    keras.callbacks.ModelCheckpoint(
        MODEL_SAVE_PATH, monitor="val_accuracy",
        save_best_only=True, verbose=1
    ),

    keras.callbacks.EarlyStopping(
        monitor="val_loss",
        patience=6,
        restore_best_weights=True,
        verbose=1
    ),

    keras.callbacks.ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.3,
        patience=3,
        min_lr=1e-7,
        verbose=1
    )
]

# =======================================================
# TRAIN PHASE 1 (Frozen)
# =======================================================
print("\n🚀 Phase 1 Training (Frozen Backbone)...")

history1 = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=EPOCHS,
    class_weight=class_weights,
    callbacks=callbacks
)

# =======================================================
# TRAIN PHASE 2 (Fine-tune)
# =======================================================
print("\n🔧 Phase 2: Fine-tuning EfficientNetB0...")

base_model.trainable = True

for layer in base_model.layers[:-30]:
    layer.trainable = False

model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=1e-5),
    loss="categorical_crossentropy",
    metrics=["accuracy", keras.metrics.TopKCategoricalAccuracy(k=3)]
)

history2 = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=10,
    class_weight=class_weights,
    callbacks=callbacks
)

# =======================================================
# FINAL TEST ACCURACY
# =======================================================
loss, acc, top3 = model.evaluate(test_gen)

print("\n========================")
print(f"🔥 Final Test Accuracy: {acc*100:.2f}%")
print(f"🔥 Final Top-3 Accuracy: {top3*100:.2f}%")
print("========================")

# =======================================================
# SAVE TRAINING HISTORY
# =======================================================
history_all = {}
combined = {**history1.history, **history2.history}

for key, values in combined.items():
    history_all[key] = [float(v) for v in values]

with open(HISTORY_SAVE_PATH, "w") as f:
    json.dump(history_all, f)

print(f"\n📄 Training history saved to: {HISTORY_SAVE_PATH}")
print(f"💾 Best model saved to: {MODEL_SAVE_PATH}")
print("\n🎉 Training Complete!")
