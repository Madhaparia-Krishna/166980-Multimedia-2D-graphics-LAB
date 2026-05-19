import cv2
import numpy as np
from math import log10, sqrt

# Load images
original = cv2.imread("photo_original.png")
compressed = cv2.imread("photo_jpeg20.jpg")

# Calculate MSE
mse = np.mean((original - compressed) ** 2)

# Calculate PSNR
if mse == 0:
    psnr = 100
else:
    psnr = 20 * log10(255.0 / sqrt(mse))

print("MSE:", mse)
print("PSNR:", psnr, "dB")