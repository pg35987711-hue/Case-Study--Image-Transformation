# transform_question_based.py

import cv2
import numpy as np

def translate_image(image, tx, ty):
    """
    Translate image using affine transformation
    tx: horizontal shift (right +, left -)
    ty: vertical shift (down +, up -)
    """
    matrix = np.float32([
        [1, 0, tx],
        [0, 1, ty]
    ])

    translated = cv2.warpAffine(
        image,
        matrix,
        (image.shape[1], image.shape[0])
    )

    return translated


def main():
    # Step 1: Read image
    image = cv2.imread(r"D:\python labsheet\labsheet 10\input3.jpg")

    if image is None:
        print("Error: Image not found")
        return

    # Step 2: Apply translation (example)
    translated = translate_image(image, tx=100, ty=50)

    # Step 3: Display results
    cv2.imshow("Original Image", image)
    cv2.imshow("Translated Image", translated)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()