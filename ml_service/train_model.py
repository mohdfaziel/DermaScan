"""
DermaScan - CNN Model Training Script
Trains a Convolutional Neural Network for skin disease classification
"""

import os
import warnings
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.utils.class_weight import compute_class_weight
import json

# Suppress TensorFlow deprecation warnings for cleaner output
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # 0=all, 1=filter INFO, 2=filter INFO+WARNING, 3=filter all
warnings.filterwarnings('ignore', category=DeprecationWarning)
warnings.filterwarnings('ignore', category=FutureWarning)
tf.compat.v1.logging.set_verbosity(tf.compat.v1.logging.ERROR)

# Configuration
DATASET_PATH = '../dataset'
TRAIN_PATH = os.path.join(DATASET_PATH, 'train')
TEST_PATH = os.path.join(DATASET_PATH, 'test')
MODEL_SAVE_PATH = './models/skin_disease_model.h5'
CLASS_NAMES_PATH = './models/class_names.json'
IMAGE_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 30
LEARNING_RATE = 0.0001

print("=" * 60)
print("DermaScan - CNN Model Training")
print("=" * 60)

# Check if dataset exists
if not os.path.exists(TRAIN_PATH):
    raise Exception(f"Training dataset not found at {TRAIN_PATH}")

if not os.path.exists(TEST_PATH):
    raise Exception(f"Test dataset not found at {TEST_PATH}")

print(f"\n✓ Dataset found")
print(f"  Train path: {TRAIN_PATH}")
print(f"  Test path: {TEST_PATH}")

# Create models directory if it doesn't exist
os.makedirs('./models', exist_ok=True)

# Data Augmentation for training
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True,
    zoom_range=0.2,
    fill_mode='nearest'
)

# Only rescaling for validation/test
test_datagen = ImageDataGenerator(rescale=1./255)

# Load training data
print("\n📊 Loading training data...")
train_generator = train_datagen.flow_from_directory(
    TRAIN_PATH,
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=True
)

# Load test data
print("📊 Loading test data...")
test_generator = test_datagen.flow_from_directory(
    TEST_PATH,
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)

# Get class information
num_classes = len(train_generator.class_indices)
class_names = list(train_generator.class_indices.keys())

print(f"\n✓ Data loaded successfully")
print(f"  Number of classes: {num_classes}")
print(f"  Training samples: {train_generator.samples}")
print(f"  Test samples: {test_generator.samples}")
print(f"\n📋 Class names:")
for idx, name in enumerate(class_names):
    print(f"  {idx}: {name}")

# Save class names for prediction
with open(CLASS_NAMES_PATH, 'w') as f:
    json.dump(class_names, f)
print(f"\n✓ Class names saved to {CLASS_NAMES_PATH}")

# Build CNN Model
print("\n🏗️  Building CNN model...")

model = keras.Sequential([
    # Input layer
    layers.Input(shape=(IMAGE_SIZE, IMAGE_SIZE, 3)),
    
    # Convolutional Block 1
    layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Convolutional Block 2
    layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Convolutional Block 3
    layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Convolutional Block 4
    layers.Conv2D(256, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(256, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Flatten and Dense layers
    layers.Flatten(),
    layers.Dense(512, activation='relu'),
    layers.BatchNormalization(),
    layers.Dropout(0.5),
    layers.Dense(256, activation='relu'),
    layers.BatchNormalization(),
    layers.Dropout(0.5),
    
    # Output layer
    layers.Dense(num_classes, activation='softmax')
])

# Compile model
model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=LEARNING_RATE),
    loss='categorical_crossentropy',
    metrics=['accuracy', keras.metrics.TopKCategoricalAccuracy(k=3, name='top_3_accuracy')]
)

print("\n✓ Model built successfully")
print(f"\n📊 Model Summary:")
model.summary()

# Callbacks
callbacks = [
    keras.callbacks.ModelCheckpoint(
        MODEL_SAVE_PATH,
        monitor='val_accuracy',
        save_best_only=True,
        verbose=1
    ),
    keras.callbacks.EarlyStopping(
        monitor='val_loss',
        patience=5,
        restore_best_weights=True,
        verbose=1
    ),
    keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=3,
        min_lr=1e-7,
        verbose=1
    )
]

# Train model
print("\n🚀 Starting training...")
print(f"  Epochs: {EPOCHS}")
print(f"  Batch size: {BATCH_SIZE}")
print(f"  Learning rate: {LEARNING_RATE}")
print("=" * 60)

history = model.fit(
    train_generator,
    epochs=EPOCHS,
    validation_data=test_generator,
    callbacks=callbacks,
    verbose=1
)

# Evaluate model
print("\n📈 Evaluating model on test data...")
test_loss, test_accuracy, test_top3_accuracy = model.evaluate(test_generator)

print("\n" + "=" * 60)
print("🎉 Training Complete!")
print("=" * 60)
print(f"Test Loss: {test_loss:.4f}")
print(f"Test Accuracy: {test_accuracy*100:.2f}%")
print(f"Test Top-3 Accuracy: {test_top3_accuracy*100:.2f}%")
print(f"\n✓ Model saved to: {MODEL_SAVE_PATH}")
print(f"✓ Class names saved to: {CLASS_NAMES_PATH}")
print("=" * 60)

# Save training history
history_path = './models/training_history.json'
history_dict = {
    'loss': [float(x) for x in history.history['loss']],
    'accuracy': [float(x) for x in history.history['accuracy']],
    'val_loss': [float(x) for x in history.history['val_loss']],
    'val_accuracy': [float(x) for x in history.history['val_accuracy']],
}

with open(history_path, 'w') as f:
    json.dump(history_dict, f)
print(f"✓ Training history saved to: {history_path}")

print("\n✅ All done! You can now start the ML service.")
