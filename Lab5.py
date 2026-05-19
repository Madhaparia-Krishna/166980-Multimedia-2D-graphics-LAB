from PIL import Image
img = Image.open("camera_photo.jpeg")
clean = Image.new(img.mode, img.size)
clean.putdata(list(img.getdata()))
clean.save("camera_photo.jpeg")
print("Saved metadata-stripped copy.")