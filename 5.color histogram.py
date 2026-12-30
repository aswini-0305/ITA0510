
import cv2
import matplotlib.pyplot as plt

def analyze_histogram(image_path):
    # Read the image
    img = cv2.imread(image_path)

    if img is None:
        print("Image not found")
        return

    # Define colors
    colors = ('b', 'g', 'r')

    # Calculate and display histogram
    for i, color in enumerate(colors):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        plt.plot(hist, color=color)

    plt.title("Color Histogram Analysis")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.xlim([0, 256])
    plt.show()

    cv2.imshow("Original Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Call the function
analyze_histogram("photo.jpg")
