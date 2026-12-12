from pathlib import Path
import json

import pandas as pd
import torch
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener
from torch.utils.data import Dataset, DataLoader
from torchvision import models, transforms
from tqdm import tqdm

register_heif_opener()

PROJECT_ROOT = Path(__file__).resolve().parents[2]
EXP_DIR = Path(__file__).resolve().parent
DATASET_SPLIT = PROJECT_ROOT / "ml" / "preprocessing" / "dataset_split.csv"

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

df = pd.read_csv(DATASET_SPLIT)
df = df[df["split"] == "test"].reset_index(drop=True)

with open(EXP_DIR / "class_names.json") as f:
    class_to_idx = json.load(f)

idx_to_class = {int(v): k for k, v in class_to_idx.items()}

transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


class TestDataset(Dataset):
    def __len__(self):
        return len(df)

    def __getitem__(self, index):
        row = df.iloc[index]
        path = PROJECT_ROOT / row["path"]

        with Image.open(path) as img:
            img = ImageOps.exif_transpose(img).convert("RGB")

        return transform(img), index


dataset = TestDataset()
loader = DataLoader(dataset, batch_size=16, shuffle=False)

model = models.resnet18(weights=None)
model.fc = torch.nn.Linear(model.fc.in_features, len(class_to_idx))

model.load_state_dict(
    torch.load(
        EXP_DIR / "best_model.pth",
        map_location=DEVICE,
        weights_only=True
    )
)

model.to(DEVICE)
model.eval()

results = []

with torch.no_grad():
    for images, indices in tqdm(loader, desc="Predicting"):
        images = images.to(DEVICE)

        probabilities = torch.softmax(model(images), dim=1)
        confidences, predictions = probabilities.max(dim=1)

        for i, index in enumerate(indices.tolist()):
            row = df.iloc[index]

            actual = row["label"]
            predicted = idx_to_class[predictions[i].item()]

            results.append({
                "filename": row["filename"],
                "path": row["path"],
                "actual": actual,
                "predicted": predicted,
                "confidence": round(
                    confidences[i].item(), 4
                ),
                "correct": actual == predicted,
            })

results_df = pd.DataFrame(results)

results_df.to_csv(
    EXP_DIR / "test_predictions.csv",
    index=False
)

errors = results_df[~results_df["correct"]]

errors.to_csv(
    EXP_DIR / "misclassified_images.csv",
    index=False
)

print(f"\nCorrect: {len(results_df) - len(errors)}")
print(f"Incorrect: {len(errors)}")

print("\nMisclassified images:")
print(
    errors[
        ["filename", "actual", "predicted", "confidence"]
    ].to_string(index=False)
)

print("\nSaved:")
print("test_predictions.csv")
print("misclassified_images.csv")