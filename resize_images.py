from PIL import Image
import os

# -------- CONFIG --------
INPUT_DIR = "Contents/mods/PipsCustomMoodlesDev/42/media/ui/Moodles/128" # folder containing 128x128 textures
OUTPUT_DIR = "Contents/mods/PipsCustomMoodlesDev/42/media/ui/Moodles/"
OUTPUT_SIZES = [96, 80, 64, 48, 32]
IMAGE_EXTENSIONS = (".png")
# ------------------------

def ensure_output_dirs():
    """Create output folders if they don't exist."""
    for size in OUTPUT_SIZES:
        os.makedirs(get_output_dir(size), exist_ok=True)

def get_output_dir(size):
    return os.path.join(OUTPUT_DIR, str(size))

def resize_textures():
    ensure_output_dirs()

    for filename in os.listdir(INPUT_DIR):
        if not filename.lower().endswith(IMAGE_EXTENSIONS):
            continue

        input_path = os.path.join(INPUT_DIR, filename)

        try:
            with Image.open(input_path) as img:
                for size in OUTPUT_SIZES:
                    resized = img.resize((size, size), Image.LANCZOS)
                    output_path = os.path.join(get_output_dir(size), filename)
                    resized.save(output_path)

            print(f"Processed: {filename}")

        except Exception as e:
            print(f"Failed to process {filename}: {e}")

if __name__ == "__main__":
    resize_textures()
