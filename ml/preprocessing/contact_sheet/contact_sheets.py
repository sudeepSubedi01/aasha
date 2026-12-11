from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
from pillow_heif import register_heif_opener
import textwrap

register_heif_opener()

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent.parent
DATASET_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_DIR = SCRIPT_DIR

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".heic"}

COLUMNS = 5
CELL_WIDTH = 240
CELL_HEIGHT = 210
THUMB_WIDTH = 220
THUMB_HEIGHT = 165


def create_contact_sheet(class_dir):
    class_name = class_dir.name

    image_paths = sorted(
        path for path in class_dir.iterdir()
        if path.is_file()
        and not path.name.startswith(".")
        and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    if not image_paths:
        print(f"No images found: {class_name}")
        return

    rows = (len(image_paths) + COLUMNS - 1) // COLUMNS

    sheet = Image.new(
        "RGB",
        (COLUMNS * CELL_WIDTH, rows * CELL_HEIGHT),
        "white"
    )
    draw = ImageDraw.Draw(sheet)

    successful = 0

    for index, image_path in enumerate(image_paths):
        try:
            with Image.open(image_path) as img:
                img = ImageOps.exif_transpose(img).convert("RGB")
                img.thumbnail((THUMB_WIDTH, THUMB_HEIGHT))

                x = (index % COLUMNS) * CELL_WIDTH
                y = (index // COLUMNS) * CELL_HEIGHT

                image_x = x + (CELL_WIDTH - img.width) // 2
                image_y = y + 5

                sheet.paste(img, (image_x, image_y))

                filename_lines = textwrap.wrap(
                    image_path.name, width=30
                )[:2]

                for line_number, line in enumerate(filename_lines):
                    draw.text(
                        (x + 8, y + 175 + line_number * 15),
                        line,
                        fill="black"
                    )

                successful += 1

        except Exception as error:
            print(f"Could not process {image_path.name}: {error}")

    output_path = OUTPUT_DIR / f"contact_sheet_{class_name}.jpg"
    sheet.save(output_path, quality=88)

    print(
        f"{class_name}: {successful}/{len(image_paths)} images "
        f"-> {output_path.name}"
    )


if __name__ == "__main__":
    if not DATASET_DIR.exists():
        raise FileNotFoundError(f"Dataset directory not found: {DATASET_DIR}")

    for class_dir in sorted(DATASET_DIR.iterdir()):
        if not class_dir.is_dir() or class_dir.name.startswith("."):
            continue
        create_contact_sheet(class_dir)

    print("\nContact sheets generated.")