from PIL import Image
# Make sure to install Pillow if you haven't already:
# python3 -m pip install --upgrade Pillow


# Define paths; you can change these to your desired input/output files
img_path = "example.jpg"
pdf_path = "output.pdf"
img = None

try:
    img = Image.open(img_path)
    
    #rgb_image = img.convert("RGB") # Uncomment if the image is in RGB mode
    #rbgb_image.save("rgb_image.jpg","PDF",resolution=100.0) # Uncomment to save the RGB image
    cmyk_image = img.convert("CMYK") # Convert image to CMYK(to get more correct priniting colors)
    cmyk_image.save(pdf_path, "PDF", resolution=100.0)
    print(f"Converted {img_path} to CMYK and saved as {pdf_path}")
except IOError:
    print(f"Failed to open image at {img_path}")

finally:
    if img is not None:       
        img.close()