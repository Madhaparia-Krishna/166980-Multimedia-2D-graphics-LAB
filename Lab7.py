from PIL import Image

img = Image.open("photo_original.png").convert("RGB")

img.save("photo_jpeg90.jpg", quality=90)
img.save("photo_jpeg50.jpg", quality=50)
img.save("photo_jpeg20.jpg", quality=20)

print("Compressed images created successfully.")