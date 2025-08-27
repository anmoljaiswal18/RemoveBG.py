# Install dependencies
!pip install -q rembg pillow onnxruntime opencv-python

from rembg import remove
from PIL import Image
from google.colab import drive
from pathlib import Path

# 1) Mount Google Drive
drive.mount('/content/drive')

# 2) Define input & output folders in Drive
input_dir  = Path("/content/drive/MyDrive/bgimages/input")   # folder with original images
output_dir = Path("/content/drive/MyDrive/bgimages/output")  # folder to save background-removed images

# Make sure output folder exists
output_dir.mkdir(parents=True, exist_ok=True)

# 3) Process all images
for img_path in input_dir.glob("*.*"):   # all files in the folder
    try:
        # Open image
        with Image.open(img_path).convert("RGBA") as im:
            # Remove background
            result = remove(im)

            # Save to output folder (keep same filename but PNG)
            out_path = output_dir / (img_path.stem + ".png")
            result.save(out_path, format="PNG")

            print(f"✅ Processed: {img_path.name} → {out_path.name}")
    except Exception as e:
        print(f"❌ Skipped {img_path.name}: {e}")

print("🎉 All done!")
