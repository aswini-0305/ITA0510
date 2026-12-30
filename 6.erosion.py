

import cv2
import numpy as np

# Read the image
img = cv2.imread("photo.jpg")

if img is None:
    print("Image not found")

else:
    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Convert grayscale image to binary
    _, binary = cv2.threshold(
        gray, 127, 255, cv2.THRESH_BINARY
    )

    # Create a larger kernel
    kernel = np.ones((15, 15), np.uint8)

    # Apply erosion
    eroded = cv2.erode(
        binary, kernel, iterations=3
    )

    # Display original image
    cv2.imshow("Original Image", binary)

    # Display eroded image
    cv2.imshow("Eroded Image", eroded)

    # Save the eroded image
    cv2.imwrite("eroded_image.jpg", eroded)

    # Wait and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Image erosion completed successfully!")
