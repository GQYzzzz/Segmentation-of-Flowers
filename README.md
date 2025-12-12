# Image Processing Project: Segmentation of Flowers

## Brief project description
In this project, we have developed an automated pipeline for flower segmentation.
The techniques utilised include colour space conversion, filtering, noise reduction, thresholding and segmentation. 
To evaluate our results, we used the dice coefficient metric to compare the datasets from their ground truths. Our methodology, validated through quantitative evaluation, demonstrates satisfactory results.


## How to run the project
Open the main file called 'coursework.py' and click the run button to get the result images.
Make sure that the paths of the images and ground truths are correct. The segmentation result using watershed method, and the pipeline example
will be displayed.
The output results will be automatically stored in the corresponding output folder after execution.


## Input parameters
Paths of the images and ground truths should be inputted.
Also, there are many functions defined with some parameters as inputs, including targeted image, iteration times, size and threshold values etc.


## Output parameters
Binary images after segmentation are outputted with 1 representing the flower areas and 0 representing the background.

## Result
The result for segmentation using the watershed method is as follows. The following image shows the result images
with original images and ground truths.

![result](result.png)

The following table shows the result of dice coefficient when comparing
each output image with its ground truth.

![dice](dice.png)

