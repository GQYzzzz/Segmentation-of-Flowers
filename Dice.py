import numpy as np


def dice_coefficient(image1, image2):
    # Convert images into binary images: 1 for foreground, 0 for background
    image1 = np.asarray(image1).astype(bool)
    image2 = np.asarray(image2).astype(bool)

    intersection = np.logical_and(image1, image2)

    dice = 2. * intersection.sum() / (image1.sum() + image2.sum())

    return dice


def check_inversion(image):
    height, width = image.shape
    center_x, center_y = width // 2, height // 2
    center_pixel = image[center_y, center_x]

    if center_pixel != 0:
        image = 255 - image
    return image
