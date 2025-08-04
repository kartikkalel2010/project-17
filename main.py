import cv2
import numpy as np
import matplotlib.pyplot as plt

# Path to the image file
image_path = "D:\\github\\project 17\\Screenshot 2025-08-03 152125.png"

# Read the image
image = cv2.imread(image_path)
if image is not None:

    # Convert the image to HSV color space
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Define color range for filtering (example: blue)
    lower_blue = np.array([100, 150, 0])
    upper_blue = np.array([140, 255, 255])
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    result = cv2.bitwise_and(image, image, mask=mask)

    # Display original and filtered images
    plt.subplot(1,2,1)
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title('Original')
    plt.axis('off')

    plt.subplot(1,2,2)
    plt.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    plt.title('Blue Filtered')
    plt.axis('off')

    plt.show()
else:
    print("Error: Could not read the image file. Please check the file path.")
