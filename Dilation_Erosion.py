import cv2
from matplotlib import pyplot as plt
import numpy as np


def opening(img, iterations, size):
    ellipse = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size, size))
    img = cv2.morphologyEx(img, cv2.MORPH_OPEN, ellipse, iterations)
    return img

def dilation(img, iterations, size):
    # rectangle = np.ones((11, 11), np.uint8)
    ellipse = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size, size))
    # cross7 = cv2.getStructuringElement(cv2.MORPH_CROSS, (7, 7))

    # Dilate the image for n times
    i = iterations
    while i > 0:
        img = cv2.dilate(img, ellipse)
        i = i - 1

    return img


def erosion(img, iterations, size):
    # rectangle = np.ones((3, 3), np.uint8)
    ellipse = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size , size))
    # cross7 = cv2.getStructuringElement(cv2.MORPH_CROSS, (7, 7))

    # Erode the image for n times
    i = iterations
    while i > 0:
        img = cv2.erode(img, ellipse)
        i = i - 1

    return img
