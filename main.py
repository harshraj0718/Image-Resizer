import os
from PIL import Image


input_folder = "input_images"   # Folder containing original images
output_folder = "output_images" # Folder where resized images will be saved


os.makedirs(output_folder, exist_ok=True)


new_size = (800, 800)


for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
        img_path = os.path.join(input_folder, filename)
        img = Image.open(img_path)

        
        img_resized = img.resize(new_size, Image.Resampling.LANCZOS)

        
        save_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".jpg")
        img_resized.save(save_path, "JPEG")

        print(f"Resized and saved: {save_path}")

print("All images resized and saved successfully!")
