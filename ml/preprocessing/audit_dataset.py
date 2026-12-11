from pathlib import Path
from collections import Counter
import hashlib
import pandas as pd

from PIL import Image
from pillow_heif import register_heif_opener

# Enable HEIC support in Pillow
register_heif_opener()

# Project paths
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"
OUTPUT_PATH = SCRIPT_DIR / "audit_report_sample.csv"

# Supported image formats
SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".heic", ".webp"}

records = []

def calculate_hash(file_path):
    """Calculate SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def audit_image(file_path, class_name):
    """Inspect one image and return its metadata."""

    record = {
        "class": class_name,
        "filename": file_path.name,
        "path": str(file_path.relative_to(PROJECT_DIR)),
        "extension": file_path.suffix.lower(),
        "file_size_kb": round(file_path.stat().st_size / 1024, 2),
        "width": None,
        "height": None,
        "image_format": None,
        "mode": None,
        "sha256": None,
        "status": "OK",
        "error": None,
    }

    try:
        with Image.open(file_path) as img:
            img.verify()

        # Reopen after verify to inspect image properties
        with Image.open(file_path) as img:
            record["width"], record["height"] = img.size
            record["image_format"] = img.format
            record["mode"] = img.mode

        record["sha256"] = calculate_hash(file_path)

    except Exception as error:
        record["status"] = "ERROR"
        record["error"] = str(error)

    return record


def main():

    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Dataset directory not found: {DATA_DIR}")

    print("=" * 65)
    print("HERITAGE IMAGE DATASET AUDIT")
    print("=" * 65)

    for class_dir in sorted(DATA_DIR.iterdir()):

        if not class_dir.is_dir():
            continue

        class_name = class_dir.name

        image_files = [
            path for path in class_dir.iterdir()
            if path.is_file()
            and path.suffix.lower() in SUPPORTED_FORMATS
        ]

        print(f"\nAuditing: {class_name} ({len(image_files)} images)")

        for image_path in sorted(image_files):
            records.append(audit_image(image_path, class_name))

    if not records:
        print("No supported images found.")
        return

    df = pd.DataFrame(records)

    # Identify exact duplicate files by SHA-256
    valid_hashes = df["sha256"].dropna()
    duplicate_hashes = valid_hashes[valid_hashes.duplicated(keep=False)].unique()

    df["is_duplicate"] = df["sha256"].isin(duplicate_hashes)

    # Save detailed report
    
    df.to_csv(OUTPUT_PATH, index=False)

    # Summary
    print("\n" + "=" * 65)
    print("DATASET SUMMARY")
    print("=" * 65)

    summary = df.groupby("class").agg(
        total_images=("filename", "count"),
        valid_images=("status", lambda x: (x == "OK").sum()),
        error_images=("status", lambda x: (x != "OK").sum()),
        total_size_kb=("file_size_kb", "sum"),
    )

    print(summary.to_string())

    print("\nImage formats:")
    print(df["extension"].value_counts().to_string())

    print("\nImage dimensions:")
    dimensions = (
        df[df["status"] == "OK"]
        .groupby(["width", "height"])
        .size()
        .sort_values(ascending=False)
    )
    print(dimensions.to_string())

    print("\nExact duplicate files:")
    print(df["is_duplicate"].sum())

    print("\nCorrupted/unreadable images:")
    print((df["status"] == "ERROR").sum())

    print(f"\nDetailed report saved to: {OUTPUT_PATH}")
    print("=" * 65)


if __name__ == "__main__":
    main()