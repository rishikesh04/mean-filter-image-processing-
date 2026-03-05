import cv2
import numpy as np

def apply_mean_filter(image_path, output_path):

    img = cv2.imread(image_path, 0)

    m, n = img.shape

    mask = np.ones((3,3)) / 9

    img_new = np.zeros((m,n))

    for i in range(1, m-1):
        for j in range(1, n-1):

            temp = img[i-1:i+2, j-1:j+2]

            img_new[i,j] = np.sum(temp * mask)

    img_new = img_new.astype(np.uint8)

    cv2.imwrite(output_path, img_new)