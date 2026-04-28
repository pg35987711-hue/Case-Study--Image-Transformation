# transform_q2_simple.py

import cv2

# Step 1: Read image
image = cv2.imread(r"D:\python labsheet\labsheet 10\input3.jpg")

if image is None:
    print("Error: Image not found")
    exit()

# Step 2: Resize to half size
resized = cv2.resize(image, None, fx=0.5, fy=0.5)

# Step 3: Display result
cv2.imshow("Original Image", image)
cv2.imshow("Half Size Image", resized)

cv2.waitKey(0)
cv2.destroyAllWindows()