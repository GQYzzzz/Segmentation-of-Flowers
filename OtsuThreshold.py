import cv2
from matplotlib import pyplot as plt
import numpy as np


def otsu_threshold(img):
    ret, img = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return img
