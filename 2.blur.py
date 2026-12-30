import cv2

# Read the image
img = cv2.imread("photo.jpg")

if img is None:
    print("Image not found")
else:
    # Apply Gaussian Blur
    blur = cv2.GaussianBlur(img, (15, 15), 0)

    # Display original image
    cv2.imshow("Original Image", img)

    # Display blurred image
    cv2.imshow("Gaussian Blur Image", blur)

    # Save blurred image
    cv2.imwrite("blur_image.jpg", blur)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
