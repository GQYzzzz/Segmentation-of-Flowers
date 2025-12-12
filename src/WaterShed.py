import cv2
from matplotlib import pyplot as plt
import numpy as np


# Apply watershed algorithm
def apply_watershed(image, open_image, threshold_value):

    sure_bg = open_image
    # sure foreground area
    dist_transform = cv2.distanceTransform(open_image, cv2.DIST_L2, 5)
    _, sure_fg = cv2.threshold(dist_transform, threshold_value * dist_transform.max(), 255, 0)

    sure_fg = np.uint8(sure_fg)
    unknown = cv2.subtract(sure_bg, sure_fg)

    _, markers = cv2.connectedComponents(sure_fg)
    markers = markers + 1
    markers[unknown == 255] = 0


    markers = cv2.watershed(image, markers)
    image[markers == -1] = [255, 0, 0]
    binary_segmentation = np.where(markers > 1, 255, 0).astype(np.uint8)
    return binary_segmentation