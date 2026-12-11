# Dynamically discovers every subdirectory inside aasha/data/raw (ignoring hidden folders like .git or .DS_Store), 
# The folder name is the class label, and the images inside are the samples for that class.
# Handles new folders and new images automatically, so you don't have to manually update the manifest.
# Outputs dataset_split.csv with required split.

from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
DATASET_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_FILE = SCRIPT_DIR / "dataset_split.csv"

EXTENSIONS = {".jpg", ".jpeg", ".heic"}


def discover_classes(dataset_dir: Path) -> list[str]:
    if not dataset_dir.exists():
        raise FileNotFoundError(f"Dataset directory not found: {dataset_dir}")

    return sorted(
        entry.name
        for entry in dataset_dir.iterdir()
        if entry.is_dir() and not entry.name.startswith(".")
    )


def collect_records(dataset_dir: Path, classes: list[str]) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []

    for class_name in classes:
        class_dir = dataset_dir / class_name

        for image_path in sorted(class_dir.iterdir()):
            if (
                image_path.is_file()
                and not image_path.name.startswith(".")
                and image_path.suffix.lower() in EXTENSIONS
            ):
                records.append({
                    "filename": image_path.name,
                    "path": str(image_path.relative_to(PROJECT_ROOT)),
                    "label": class_name,
                })

    return records


def main() -> None:
    classes = discover_classes(DATASET_DIR)
    if not classes:
        raise ValueError(f"No class folders found in {DATASET_DIR}")

    records = collect_records(DATASET_DIR, classes)
    if not records:
        raise ValueError(
            f"No matching images ({sorted(EXTENSIONS)}) found in {DATASET_DIR}"
        )

    df = pd.DataFrame(records)

    # First separate 15% for testing.
    train_val, test = train_test_split(
        df,
        test_size=0.15,
        stratify=df["label"],
        random_state=42,
    )

    # Then separate 15% of the original dataset for validation.
    train, val = train_test_split(
        train_val,
        test_size=0.15 / 0.85,
        stratify=train_val["label"],
        random_state=42,
    )

    train = train.assign(split="train")
    val = val.assign(split="validation")
    test = test.assign(split="test")

    manifest = pd.concat([train, val, test], ignore_index=True)
    manifest.to_csv(OUTPUT_FILE, index=False)

    print(f"Project root: {PROJECT_ROOT}")
    print(f"Discovered {len(classes)} classes: {classes}")
    print(f"Manifest saved: {OUTPUT_FILE}")
    print(f"\nTotal images: {len(manifest)}")
    print("\nSplit distribution:")
    print(manifest.groupby(["label", "split"]).size().unstack(fill_value=0))
    print("\nOverall split sizes:")
    print(manifest["split"].value_counts())


if __name__ == "__main__":
    main()