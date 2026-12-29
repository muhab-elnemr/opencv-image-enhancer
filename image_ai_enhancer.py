import cv2
import numpy as np
import os

# ---------- Select image ----------
folder = r"C:\Users\ELkayan\Desktop\Vision Project"   # Change YOUR_NAME

image_number = input("Enter image number (e.g. 1, 2, 3): ")

possible_ext = [".jpg", ".jpeg", ".png", ".bmp", ".tiff"]

image_path = None
for ext in possible_ext:
    test_path = os.path.join(folder, image_number + ext)
    if os.path.exists(test_path):
        image_path = test_path
        break

if image_path is None:
    print("Error: Image not found with any extension.")
    exit()

img = cv2.imread(image_path)

if img is None:
    print("Error: Unable to load image.")
    exit()

# ---------- Select experiment ----------
print("\nChoose experiment:")
print("1 - High Contrast")
print("2 - Low Contrast")
print("3 - High Brightness")
print("4 - Low Brightness")

choice = input("Enter option (1–4): ")

# ---------- Apply enhancement ----------
if choice == "1":
    print("\nApplying High Contrast...")
    result = cv2.convertScaleAbs(img, alpha=1.5, beta=0)

elif choice == "2":
    print("\nApplying Low Contrast...")
    result = cv2.convertScaleAbs(img, alpha=0.6, beta=0)

elif choice == "3":
    print("\nApplying High Brightness...")
    result = cv2.convertScaleAbs(img, alpha=1.0, beta=60)

elif choice == "4":
    print("\nApplying Low Brightness...")
    result = cv2.convertScaleAbs(img, alpha=1.0, beta=-60)

else:
    print("Invalid option.")
    exit()

# ---------- Show results ----------
cv2.imshow("Original Image", img)
cv2.imshow("Enhanced Image", result)

cv2.waitKey(0)
cv2.destroyAllWindows()