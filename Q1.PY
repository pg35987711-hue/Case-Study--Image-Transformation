# transform_q1_industry.py

import cv2
import numpy as np
import argparse
import logging
from pathlib import Path


class ImageRotator:
    """
    Industry-Level Image Rotation Tool
    - Rotates image by given angle
    - Auto adjusts canvas to avoid cropping
    - Provides clean visualization
    """

    def __init__(self, image_path: str, angle: float):
        self.image_path = Path(image_path)
        self.angle = angle
        self.image = None
        self.rotated = None

        logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    def load_image(self):
        if not self.image_path.exists():
            raise FileNotFoundError("Image not found")

        self.image = cv2.imread(str(self.image_path))
        if self.image is None:
            raise ValueError("Failed to load image")

        logging.info("Image loaded successfully")

    def rotate_image(self):
        (h, w) = self.image.shape[:2]
        center = (w // 2, h // 2)

        # Rotation matrix
        matrix = cv2.getRotationMatrix2D(center, self.angle, 1.0)

        # Compute new bounding dimensions
        cos = abs(matrix[0, 0])
        sin = abs(matrix[0, 1])

        new_w = int((h * sin) + (w * cos))
        new_h = int((h * cos) + (w * sin))

        # Adjust rotation matrix
        matrix[0, 2] += (new_w / 2) - center[0]
        matrix[1, 2] += (new_h / 2) - center[1]

        # Perform rotation
        self.rotated = cv2.warpAffine(self.image, matrix, (new_w, new_h))

        logging.info(f"Image rotated by {self.angle} degrees")

    def display(self):
        # Side-by-side comparison
        combined = cv2.hconcat([self.image, cv2.resize(self.rotated, (self.image.shape[1], self.image.shape[0]))])

        cv2.putText(combined, "Original", (50, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.putText(combined, "Rotated", (self.image.shape[1] + 50, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow("Image Rotation Tool", combined)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    def run(self):
        self.load_image()
        self.rotate_image()
        self.display()


def parse_args():
    parser = argparse.ArgumentParser(description="Image Rotation Tool")
    parser.add_argument("--image", default=r"D:\python labsheet\labsheet 10\input3.jpg")
    parser.add_argument("--angle", type=float, default=45, help="Rotation angle")
    return parser.parse_args()


if __name__ == "__main__":
    tool = ImageRotator("input3.jpg", 45)
    tool.run()