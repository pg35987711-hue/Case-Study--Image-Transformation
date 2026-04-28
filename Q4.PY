# transform_q4_question_based.py

import cv2

def flip_image(image):
    """
    Flip image:
    - Horizontal flip (mirror left-right)
    - Vertical flip (mirror up-down)
    """
    horizontal = cv2.flip(image, 1)  # left ↔ right
    vertical = cv2.flip(image, 0)    # up ↕ down

    return horizontal, vertical


def main():
    # Step 1: Read image
    image = cv2.imread("D:\\python labsheet\\labsheet 10\\input3.jpg")

    if image is None:
        print("Error: Image not found")
        return

    # Step 2: Flip image
    h_flip, v_flip = flip_image(image)

    # Step 3: Display results
    cv2.imshow("Original Image", image)
    cv2.imshow("Horizontal Flip", h_flip)
    cv2.imshow("Vertical Flip", v_flip)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()