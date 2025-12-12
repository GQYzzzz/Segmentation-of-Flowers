import cv2
import os


def output(image, image_path):
    file_name_with_extension = os.path.basename(image_path)
    file_name, extension = os.path.splitext(file_name_with_extension)

    if file_name == 'easy_1' or file_name == 'easy_2' or file_name == 'easy_3':
        folder_path = './dataset/output/easy'
        full_path = os.path.join(folder_path, file_name_with_extension)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        cv2.imwrite(full_path, image)

    if file_name == 'medium_1' or file_name == 'medium_2' or file_name == 'medium_3':
        folder_path = './dataset/output/medium'
        full_path = os.path.join(folder_path, file_name_with_extension)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        cv2.imwrite(full_path, image)

    if file_name == 'hard_1' or file_name == 'hard_2' or file_name == 'hard_3':
        folder_path = './dataset/output/hard'
        full_path = os.path.join(folder_path, file_name_with_extension)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        cv2.imwrite(full_path, image)
