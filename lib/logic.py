from rembg import remove
from PIL import Image

def process_image(input_path, output_path):
  with Image.open(input_path) as input_img:
    output_img = remove(input_img)
    output_img.save(output_path)