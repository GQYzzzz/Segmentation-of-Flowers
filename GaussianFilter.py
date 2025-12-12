import cv2
from matplotlib import pyplot as plt
import numpy as np


def gaussian_filter(img, iterations, size, sigmaX):
    # Gaussian Filtering for n times
    i = iterations
    while i > 0:
        # img = cv2.GaussianBlur(img, (3, 3), 0.5)
        # img = cv2.GaussianBlur(img, (7, 7), 1.0)
        img = cv2.GaussianBlur(img, (size, size), sigmaX)
        # img = cv2.GaussianBlur(img, (11, 11), 2.0)
        # img = cv2.bilateralFilter(img, 11, 75, 75)
        i = i - 1

    return img
