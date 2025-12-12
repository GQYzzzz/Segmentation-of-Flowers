import cv2
from matplotlib import pyplot as plt
import numpy as np


def median_filter(img, iterations, size):
    # Median Filtering
    i = iterations
    while i > 0:
        img = cv2.medianBlur(img, size)
        i = i - 1

    return img
