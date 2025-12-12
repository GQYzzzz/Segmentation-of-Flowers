import numpy as np
import cv2


# Region Grow:
#   running this script will load an image, 
#   clicking on this image will then set that as the start point, and begin to 'expand' from that point
#   If the neighbouring pixles are within the 'threshold' range, they are marked True,
#   and their neighbours are then checked.
#   Try running with different start points, and thresholds.
#
#   I think there is scope to have a map of seeds within the range of a different, more generic
#   segmentation algos, then with a small threshold run this for them, then 'or' the results.


# sets the seed - easier to know where
def on_mouse(event, x, y, flags, params):
    global seed
    if event == cv2.EVENT_LBUTTONDOWN:
        seed = (x, y)


def regiongrow(img, seed, threshold):
    height, width = img.shape
    # areas visited
    visited = np.zeros((height, width))
    # result of region growing
    result = np.zeros((height, width))

    pixel_list = [seed]

    while pixel_list:
        x, y = pixel_list.pop()

        # Ensure the x and y is within the image bounds and the area has not been visited
        if x < 0 or y < 0 or x >= width or y >= height or visited[y, x] == 1:
            continue

        visited[y, x] = 1

        # Check if the difference in pixel intensity is within the threshold set
        if abs(int(img[y, x]) - int(img[seed[1], seed[0]])) <= threshold:
            result[y, x] = 255  # white

            # Add the neighbouring pixels to the list to check
            pixel_list.append((x + 1, y))
            pixel_list.append((x - 1, y))
            pixel_list.append((x, y + 1))
            pixel_list.append((x, y - 1))

    return result


# Setup
seed = None


def utilize(img):
    # img = cv2.imread('./dataset/images/easy/easy_1.jpg', cv2.IMREAD_GRAYSCALE)
    """
    cv2.namedWindow("Image")
    cv2.setMouseCallback('Image', on_mouse)

    while seed is None:
        cv2.imshow('Image', img)
        cv2.waitKey(1)
    cv2.destroyAllWindows()
    """
    seed = (300,300)
    # Adjust the threshold - Lower means LESS tolerance.
    threshold = 25

    result = regiongrow(img, seed, threshold)
    return result

    # cv2.imshow("Region Growing", result)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()
