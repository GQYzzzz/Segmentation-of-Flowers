import cv2
from matplotlib import pyplot as plt
from MedianFilter import median_filter
from OtsuThreshold import otsu_threshold
from GaussianFilter import gaussian_filter
import Dilation_Erosion
from WaterShed import apply_watershed
import Split_Merge
import RegionGrow
import Dice
from Output import output
import GroundTruthConversion

# image paths
image_path1 = "./dataset/images/easy/easy_1.jpg"
image_path2 = "./dataset/images/easy/easy_2.jpg"
image_path3 = "./dataset/images/easy/easy_3.jpg"
image_path4 = "./dataset/images/medium/medium_1.jpg"
image_path5 = "./dataset/images/medium/medium_2.jpg"
image_path6 = "./dataset/images/medium/medium_3.jpg"
image_path7 = "./dataset/images/hard/hard_1.jpg"
image_path8 = "./dataset/images/hard/hard_2.jpg"
image_path9 = "./dataset/images/hard/hard_3.jpg"

# read images
img1 = cv2.imread(image_path1)
img2 = cv2.imread(image_path2)
img3 = cv2.imread(image_path3)
img4 = cv2.imread(image_path4)
img5 = cv2.imread(image_path5)
img6 = cv2.imread(image_path6)
img7 = cv2.imread(image_path7)
img8 = cv2.imread(image_path8)
img9 = cv2.imread(image_path9)

# convert to gray scale
gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
gray3 = cv2.cvtColor(img3, cv2.COLOR_BGR2GRAY)
gray4 = cv2.cvtColor(img4, cv2.COLOR_BGR2GRAY)
gray5 = cv2.cvtColor(img5, cv2.COLOR_BGR2GRAY)
gray6 = cv2.cvtColor(img6, cv2.COLOR_BGR2GRAY)
gray7 = cv2.cvtColor(img7, cv2.COLOR_BGR2GRAY)
gray8 = cv2.cvtColor(img8, cv2.COLOR_BGR2GRAY)
gray9 = cv2.cvtColor(img9, cv2.COLOR_BGR2GRAY)

# read and binarize ground truths
gt1 = cv2.imread("./dataset/ground_truths/easy/easy_1.png")
gt_1 = GroundTruthConversion.convert(gt1)
gt2 = cv2.imread("./dataset/ground_truths/easy/easy_2.png")
gt_2 = GroundTruthConversion.convert(gt2)
gt3 = cv2.imread("./dataset/ground_truths/easy/easy_3.png")
gt_3 = GroundTruthConversion.convert(gt3)
gt4 = cv2.imread("./dataset/ground_truths/medium/medium_1.png")
gt_4 = GroundTruthConversion.convert(gt4)
gt5 = cv2.imread("./dataset/ground_truths/medium/medium_2.png")
gt_5 = GroundTruthConversion.convert(gt5)
gt6 = cv2.imread("./dataset/ground_truths/medium/medium_3.png")
gt_6 = GroundTruthConversion.convert(gt6)
gt7 = cv2.imread("./dataset/ground_truths/hard/hard_1.png")
gt_7 = GroundTruthConversion.convert(gt7)
gt8 = cv2.imread("./dataset/ground_truths/hard/hard_2.png")
gt_8 = GroundTruthConversion.convert(gt8)
gt9 = cv2.imread("./dataset/ground_truths/hard/hard_3.png")
gt_9 = GroundTruthConversion.convert(gt9)

gt1 = cv2.cvtColor(gt1, cv2.COLOR_BGR2RGB)
gt2 = cv2.cvtColor(gt2, cv2.COLOR_BGR2RGB)
gt3 = cv2.cvtColor(gt3, cv2.COLOR_BGR2RGB)
gt4 = cv2.cvtColor(gt4, cv2.COLOR_BGR2RGB)
gt5 = cv2.cvtColor(gt5, cv2.COLOR_BGR2RGB)
gt6 = cv2.cvtColor(gt6, cv2.COLOR_BGR2RGB)
gt7 = cv2.cvtColor(gt7, cv2.COLOR_BGR2RGB)
gt8 = cv2.cvtColor(gt8, cv2.COLOR_BGR2RGB)
gt9 = cv2.cvtColor(gt9, cv2.COLOR_BGR2RGB)

img_rgb1 = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)
img_rgb2 = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
img_rgb3 = cv2.cvtColor(img3, cv2.COLOR_BGR2RGB)
img_rgb4 = cv2.cvtColor(img4, cv2.COLOR_BGR2RGB)
img_rgb5 = cv2.cvtColor(img5, cv2.COLOR_BGR2RGB)
img_rgb6 = cv2.cvtColor(img6, cv2.COLOR_BGR2RGB)
img_rgb7 = cv2.cvtColor(img7, cv2.COLOR_BGR2RGB)
img_rgb8 = cv2.cvtColor(img8, cv2.COLOR_BGR2RGB)
img_rgb9 = cv2.cvtColor(img9, cv2.COLOR_BGR2RGB)

# Now, start with a little bit of noise reduction
median_filter1 = median_filter(gray1, 2, 5)
median_filter2 = median_filter(gray2, 2, 5)
median_filter3 = median_filter(gray3, 2, 5)
median_filter4 = median_filter(gray4, 2, 5)
median_filter5 = median_filter(gray5, 2, 5)
median_filter6 = median_filter(gray6, 2, 5)
median_filter7 = median_filter(gray7, 2, 5)
median_filter8 = median_filter(gray8, 2, 5)
median_filter9 = median_filter(gray9, 2, 5)

# apply Gaussian filtering
gaussian_1 = gaussian_filter(gray1, 25, 9, 1.75)
gaussian_2 = gaussian_filter(gray2, 25, 9, 1.75)
gaussian_3 = gaussian_filter(gray3, 25, 9, 1.75)
gaussian_4 = gaussian_filter(gray4, 25, 9, 1.75)
gaussian_5 = gaussian_filter(gray5, 25, 9, 1.75)
gaussian_6 = gaussian_filter(gray6, 25, 9, 1.75)
gaussian_7 = gaussian_filter(gray7, 25, 9, 1.75)
gaussian_8 = gaussian_filter(gray8, 25, 9, 1.75)
gaussian_9 = gaussian_filter(gray9, 25, 9, 1.75)

# apply Otsu thresholding
otsu_1 = otsu_threshold(gaussian_1)
otsu_2 = otsu_threshold(gaussian_2)
otsu_3 = otsu_threshold(gaussian_3)
otsu_4 = otsu_threshold(gaussian_4)
otsu_5 = otsu_threshold(gaussian_5)
otsu_6 = otsu_threshold(gaussian_6)
otsu_7 = otsu_threshold(gaussian_7)
otsu_8 = otsu_threshold(gaussian_8)
otsu_9 = otsu_threshold(gaussian_9)

# open the image
opening1 = Dilation_Erosion.opening(otsu_1, 1, 25)
opening2 = Dilation_Erosion.opening(otsu_2, 1, 25)
opening3 = Dilation_Erosion.opening(otsu_3, 1, 25)
opening4 = Dilation_Erosion.opening(otsu_4, 1, 25)
opening5 = Dilation_Erosion.opening(otsu_5, 1, 25)
opening6 = Dilation_Erosion.opening(otsu_6, 1, 25)
opening7 = Dilation_Erosion.opening(otsu_7, 1, 25)
opening8 = Dilation_Erosion.opening(otsu_8, 1, 25)
opening9 = Dilation_Erosion.opening(otsu_9, 1, 25)

# dilate the image
dilation1 = Dilation_Erosion.dilation(opening1, 3, 15)
dilation2 = Dilation_Erosion.dilation(opening2, 3, 15)
dilation3 = Dilation_Erosion.dilation(opening3, 3, 15)
dilation4 = Dilation_Erosion.dilation(opening4, 3, 15)
dilation5 = Dilation_Erosion.dilation(opening5, 3, 15)
dilation6 = Dilation_Erosion.dilation(opening6, 3, 15)
dilation7 = Dilation_Erosion.dilation(opening7, 3, 15)
dilation8 = Dilation_Erosion.dilation(opening8, 3, 15)
dilation9 = Dilation_Erosion.dilation(opening9, 3, 15)

# erode the image
erode1 = Dilation_Erosion.erosion(dilation1, 3, 13)
erode2 = Dilation_Erosion.erosion(dilation2, 3, 13)
erode3 = Dilation_Erosion.erosion(dilation3, 3, 13)
erode4 = Dilation_Erosion.erosion(dilation4, 3, 13)
erode5 = Dilation_Erosion.erosion(dilation5, 3, 13)
erode6 = Dilation_Erosion.erosion(dilation6, 3, 13)
erode7 = Dilation_Erosion.erosion(dilation7, 3, 13)
erode8 = Dilation_Erosion.erosion(dilation8, 3, 13)
erode9 = Dilation_Erosion.erosion(dilation9, 3, 13)

# apply watershed segmentation
watershed1 = apply_watershed(img_rgb1, dilation1, 0.6)
watershed2 = apply_watershed(img_rgb2, dilation2, 0.6)
watershed3 = apply_watershed(img_rgb3, dilation3, 0.6)
watershed4 = apply_watershed(img_rgb4, dilation4, 0.6)
watershed5 = apply_watershed(img_rgb5, dilation5, 0.6)
watershed6 = apply_watershed(img_rgb6, dilation6, 0.6)
watershed7 = apply_watershed(img_rgb7, dilation7, 0.6)
watershed8 = apply_watershed(img_rgb8, dilation8, 0.6)
watershed9 = apply_watershed(img_rgb9, dilation9, 0.6)

# preprocessing results
fig, axs = plt.subplots(3, 8, figsize=(13, 6))

# originals
axs[0, 0].imshow(gray1, cmap="gray")
axs[0, 0].set_title('Original')
axs[1, 0].imshow(gray2, cmap="gray")
axs[2, 0].imshow(gray3, cmap="gray")
# median filters
axs[0, 1].imshow(median_filter1, cmap="gray")
axs[0, 1].set_title('Median')
axs[1, 1].imshow(median_filter2, cmap="gray")
axs[2, 1].imshow(median_filter3, cmap="gray")
# gaussian filters
axs[0, 2].imshow(gaussian_1, cmap="gray")
axs[1, 2].imshow(gaussian_2, cmap="gray")
axs[2, 2].imshow(gaussian_3, cmap="gray")
axs[0, 2].set_title('Gaussian')
# otsu with gaussian
axs[0, 3].imshow(otsu_1, cmap="gray")
axs[1, 3].imshow(otsu_2, cmap="gray")
axs[2, 3].imshow(otsu_3, cmap="gray")
axs[0, 3].set_title('Otsu')
# opening the image
axs[0, 4].imshow(opening1, cmap="gray")
axs[1, 4].imshow(opening2, cmap="gray")
axs[2, 4].imshow(opening3, cmap="gray")
axs[0, 4].set_title('Opening')
# dilating the image
axs[0, 5].imshow(dilation1, cmap="gray")
axs[1, 5].imshow(dilation2, cmap="gray")
axs[2, 5].imshow(dilation3, cmap="gray")
axs[0, 5].set_title('Dilating')
# eroding the image
axs[0, 6].imshow(erode1, cmap="gray")
axs[1, 6].imshow(erode2, cmap="gray")
axs[2, 6].imshow(erode3, cmap="gray")
axs[0, 6].set_title('Eroding')

# show watershed
axs[0, 7].imshow(watershed1, cmap="gray")
axs[1, 7].imshow(watershed2, cmap="gray")
axs[2, 7].imshow(watershed3, cmap="gray")
axs[0, 7].set_title('Watershed')
plt.setp(axs, xticks=[], yticks=[])

# Print dice coefficient of the watershed
print("Dice coefficient of Watershed:")
ws1 = 255 - watershed1
ws2 = 255 - watershed2
ws3 = 255 - watershed3
ws4 = 255 - watershed4
ws5 = 255 - watershed5
ws6 = 255 - watershed6
ws7 = 255 - watershed7
ws8 = 255 - watershed8
ws9 = 255 - watershed9
print(Dice.dice_coefficient(ws1, gt_1))
print(Dice.dice_coefficient(ws2, gt_2))
print(Dice.dice_coefficient(ws3, gt_3))
print(Dice.dice_coefficient(ws4, gt_4))
print(Dice.dice_coefficient(ws5, gt_5))
print(Dice.dice_coefficient(ws6, gt_6))
print(Dice.dice_coefficient(ws7, gt_7))
print(Dice.dice_coefficient(ws8, gt_8))
print(Dice.dice_coefficient(ws9, gt_9))

# final results
fig2, axs2 = plt.subplots(2, 9, figsize=(13, 6))

# original
axs2[0, 0].imshow(img_rgb1, cmap="gray")
axs2[0, 0].set_title('Original')
axs2[0, 1].imshow(img_rgb2, cmap="gray")
axs2[0, 2].imshow(img_rgb3, cmap="gray")
axs2[0, 3].imshow(img_rgb4, cmap="gray")
axs2[0, 4].imshow(img_rgb5, cmap="gray")
axs2[0, 5].imshow(img_rgb6, cmap="gray")
axs2[0, 6].imshow(img_rgb7, cmap="gray")
axs2[0, 7].imshow(img_rgb8, cmap="gray")
axs2[0, 8].imshow(img_rgb9, cmap="gray")

# watershed
axs2[1, 0].imshow(ws1, cmap="gray")
axs2[1, 0].set_title('Watershed')
axs2[1, 1].imshow(ws2, cmap="gray")
axs2[1, 2].imshow(ws3, cmap="gray")
axs2[1, 3].imshow(ws4, cmap="gray")
axs2[1, 4].imshow(ws5, cmap="gray")
axs2[1, 5].imshow(ws6, cmap="gray")
axs2[1, 6].imshow(ws7, cmap="gray")
axs2[1, 7].imshow(ws8, cmap="gray")
axs2[1, 8].imshow(ws9, cmap="gray")
plt.setp(axs2, xticks=[], yticks=[])

output(ws1, image_path1)
output(ws2, image_path2)
output(ws3, image_path3)
output(ws4, image_path4)
output(ws5, image_path5)
output(ws6, image_path6)
output(ws7, image_path7)
output(ws8, image_path8)
output(ws9, image_path9)

plt.show()
