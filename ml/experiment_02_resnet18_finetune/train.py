from pathlib import Path
import json
import random

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import matplotlib.pyplot as plt

from PIL import Image, ImageOps
from pillow_heif import register_heif_opener
from torch.utils.data import Dataset, DataLoader
from torchvision import models, transforms
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)
from tqdm import tqdm

# --------------------------------------------------
# Configuration
# --------------------------------------------------

register_heif_opener()

PROJECT_ROOT = Path(__file__).resolve().parents[2]
EXP_DIR = Path(__file__).resolve().parent
DATASET_SPLIT = PROJECT_ROOT / "ml" / "preprocessing" / "dataset_split.csv"

MODEL_PATH = EXP_DIR / "best_model.pth"
HISTORY_PATH = EXP_DIR / "training_history.csv"
CLASS_NAMES = EXP_DIR / "class_names.json"
CONFUSION_PATH = EXP_DIR / "confusion_matrix.png"

IMAGE_SIZE = 224
BATCH_SIZE = 16
EPOCHS = 20
LEARNING_RATE = 0.0001
NUM_WORKERS = 2
SEED = 42

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Reproducibility
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)

if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)

print(f"Using device: {DEVICE}")

# --------------------------------------------------
# Load split manifest
# --------------------------------------------------

df = pd.read_csv(DATASET_SPLIT)

required_columns = {"path", "label", "split"}
if not required_columns.issubset(df.columns):
    raise ValueError("Manifest is missing required columns.")

class_names = sorted(df["label"].unique().tolist())
class_to_idx = {
    class_name: index
    for index, class_name in enumerate(class_names)
}

with open(CLASS_NAMES, "w") as f:
    json.dump(class_to_idx, f, indent=4)

print("\nClasses:")
for name, index in class_to_idx.items():
    print(f"{index}: {name}")

# --------------------------------------------------
# Image transformations
# --------------------------------------------------

train_transform = transforms.Compose([
    transforms.Resize(256),
    transforms.RandomResizedCrop(
        IMAGE_SIZE,
        scale=(0.90, 1.0)
    ),
    transforms.RandomHorizontalFlip(p=0.5),
    transforms.RandomRotation(degrees=8),
    transforms.ColorJitter(
        brightness=0.15,
        contrast=0.15,
        saturation=0.10
    ),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    ),
])

eval_transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(IMAGE_SIZE),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    ),
])

# --------------------------------------------------
# Dataset
# --------------------------------------------------

class TempleDataset(Dataset):

    def __init__(self, dataframe, transform=None):
        self.dataframe = dataframe.reset_index(drop=True)
        self.transform = transform

    def __len__(self):
        return len(self.dataframe)

    def __getitem__(self, index):
        row = self.dataframe.iloc[index]

        image_path = PROJECT_ROOT / row["path"]
        label = class_to_idx[row["label"]]

        with Image.open(image_path) as image:
            image = ImageOps.exif_transpose(image).convert("RGB")

        if self.transform:
            image = self.transform(image)

        return image, label


train_df = df[df["split"] == "train"]
val_df = df[df["split"] == "validation"]
test_df = df[df["split"] == "test"]

train_dataset = TempleDataset(train_df, train_transform)
val_dataset = TempleDataset(val_df, eval_transform)
test_dataset = TempleDataset(test_df, eval_transform)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True,
    num_workers=NUM_WORKERS,
    pin_memory=torch.cuda.is_available(),
)

val_loader = DataLoader(
    val_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=NUM_WORKERS,
    pin_memory=torch.cuda.is_available(),
)

test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=NUM_WORKERS,
    pin_memory=torch.cuda.is_available(),
)

print("\nDataset sizes:")
print(f"Training:   {len(train_dataset)}")
print(f"Validation: {len(val_dataset)}")
print(f"Testing:    {len(test_dataset)}")

# --------------------------------------------------
# Model: ResNet18 partial fine-tuning
# --------------------------------------------------

print("\nLoading pretrained ResNet18...")

weights = models.ResNet18_Weights.DEFAULT
model = models.resnet18(weights=weights)

# Freeze all pretrained parameters first
for parameter in model.parameters():
    parameter.requires_grad = False

# Replace the final classification layer
model.fc = nn.Linear(
    model.fc.in_features,
    len(class_names)
)

# Unfreeze the final convolutional block
for parameter in model.layer4.parameters():
    parameter.requires_grad = True

# The new classification layer is trainable by default
for parameter in model.fc.parameters():
    parameter.requires_grad = True

model = model.to(DEVICE)

# Display trainable parameter count
trainable_parameters = sum(
    parameter.numel()
    for parameter in model.parameters()
    if parameter.requires_grad
)

total_parameters = sum(
    parameter.numel()
    for parameter in model.parameters()
)

print(
    f"Trainable parameters: {trainable_parameters:,} "
    f"/ {total_parameters:,}"
)

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    [
        {"params": model.layer4.parameters()},
        {"params": model.fc.parameters()},
    ],
    lr=LEARNING_RATE
)

# --------------------------------------------------
# Training and validation
# --------------------------------------------------

history = []
best_val_accuracy = 0.0

for epoch in range(EPOCHS):

    # Training
    model.train()

    # Keep frozen backbone BatchNorm layers in evaluation mode
    model.bn1.eval()
    model.layer1.eval()
    model.layer2.eval()
    model.layer3.eval()

    running_loss = 0.0
    correct = 0
    total = 0

    progress = tqdm(
        train_loader,
        desc=f"Epoch {epoch + 1}/{EPOCHS}"
    )

    for images, labels in progress:

        images = images.to(DEVICE)
        labels = labels.to(DEVICE)

        optimizer.zero_grad()

        outputs = model(images)
        loss = criterion(outputs, labels)

        loss.backward()
        optimizer.step()

        running_loss += loss.item() * images.size(0)

        predictions = outputs.argmax(dim=1)
        correct += (predictions == labels).sum().item()
        total += labels.size(0)

        progress.set_postfix(loss=f"{loss.item():.4f}")

    train_loss = running_loss / total
    train_accuracy = correct / total

    # Validation
    model.eval()

    val_loss_total = 0.0
    val_correct = 0
    val_total = 0

    with torch.no_grad():

        for images, labels in val_loader:

            images = images.to(DEVICE)
            labels = labels.to(DEVICE)

            outputs = model(images)
            loss = criterion(outputs, labels)

            val_loss_total += loss.item() * images.size(0)

            predictions = outputs.argmax(dim=1)
            val_correct += (predictions == labels).sum().item()
            val_total += labels.size(0)

    val_loss = val_loss_total / val_total
    val_accuracy = val_correct / val_total

    history.append({
        "epoch": epoch + 1,
        "train_loss": train_loss,
        "train_accuracy": train_accuracy,
        "val_loss": val_loss,
        "val_accuracy": val_accuracy,
    })

    print(
        f"\nEpoch {epoch + 1}/{EPOCHS} | "
        f"Train Loss: {train_loss:.4f} | "
        f"Train Acc: {train_accuracy:.2%} | "
        f"Val Loss: {val_loss:.4f} | "
        f"Val Acc: {val_accuracy:.2%}"
    )

    # Save best model using validation accuracy
    if val_accuracy > best_val_accuracy:

        best_val_accuracy = val_accuracy

        torch.save(model.state_dict(), MODEL_PATH)

        print("Best model checkpoint saved.")

# Save training history
pd.DataFrame(history).to_csv(HISTORY_PATH, index=False)

# --------------------------------------------------
# Test evaluation
# --------------------------------------------------

print("\nLoading best checkpoint for test evaluation...")

model.load_state_dict(
    torch.load(
        MODEL_PATH,
        map_location=DEVICE,
        weights_only=True
    )
)

model.eval()

all_predictions = []
all_labels = []

with torch.no_grad():

    for images, labels in tqdm(test_loader, desc="Testing"):

        images = images.to(DEVICE)

        outputs = model(images)
        predictions = outputs.argmax(dim=1)

        all_predictions.extend(predictions.cpu().numpy())
        all_labels.extend(labels.numpy())

test_accuracy = np.mean(
    np.array(all_predictions) == np.array(all_labels)
)

print(f"\nTest Accuracy: {test_accuracy:.2%}")

print("\nClassification Report:")
print(
    classification_report(
        all_labels,
        all_predictions,
        labels=list(range(len(class_names))),
        target_names=class_names,
        zero_division=0
    )
)

# --------------------------------------------------
# Confusion matrix
# --------------------------------------------------

cm = confusion_matrix(
    all_labels,
    all_predictions,
    labels=list(range(len(class_names)))
)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=class_names
)

fig, ax = plt.subplots(figsize=(11, 9))

display.plot(
    ax=ax,
    cmap="Blues",
    xticks_rotation=45,
    colorbar=False
)

plt.title("ResNet18 - Temple Classification")
plt.tight_layout()
plt.savefig(CONFUSION_PATH, dpi=200)
plt.close()

print("\nExperiment completed.")
print(f"Best model: {MODEL_PATH}")
print(f"History: {HISTORY_PATH}")
print(f"Confusion matrix: {CONFUSION_PATH}")
print(f"Class mapping: {CLASS_NAMES}")