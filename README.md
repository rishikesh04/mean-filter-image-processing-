Here is a **complete README you can paste directly into `README.md`**.
It also fixes the **image display issue** and shows **Before → After side-by-side** using a table (works properly on GitHub).

---

# Mean Filter Implementation in Python (Low Pass Spatial Domain Filtering)

This project demonstrates the implementation of a **Mean Filter (Averaging Filter)** using **Python, NumPy, and OpenCV**.

A mean filter is a **low-pass spatial filter** used in **image processing** to smooth images and reduce noise by replacing each pixel value with the **average value of its neighboring pixels**.

---

## Objective

The goal of this project is to:

* Understand **spatial domain filtering**
* Implement **mean filtering manually**
* Perform **image convolution using Python**
* Observe the **blurring effect produced by a low-pass filter**

---

## Mean Filter Kernel

The **3×3 averaging mask** used in this implementation is:

```
1/9  1/9  1/9
1/9  1/9  1/9
1/9  1/9  1/9
```

or

```
[1 1 1
 1 1 1
 1 1 1] / 9
```

Each pixel is replaced with the **average of itself and its eight neighboring pixels**.

---

## Technologies Used

* Python
* NumPy
* OpenCV

---

## Project Structure

```
Mean-Filter-Image-Processing
│
├── mean_filter.py
├── sample.png
├── output.png
└── README.md
```

---

## Algorithm

1. Read the input image in **grayscale** using OpenCV.
2. Get the **dimensions of the image**.
3. Create a **3×3 averaging mask**.
4. Slide the mask across the image.
5. Multiply neighboring pixels with mask values.
6. Add the results to compute the **average intensity**.
7. Store the value in a new output image.
8. Save the processed image.

---

## Results

| Input Image (Before Filtering)     | Output Image (After Mean Filter)   |
| ---------------------------------- | ---------------------------------- |
|<img src="sample.png" width="350"> | <img src="output.png" width="350"> |

The output image becomes **smoother and slightly blurred**, which reduces noise and high-frequency components.

---

## How to Run the Project

### 1. Install Required Libraries

```bash
pip install opencv-python numpy
```

### 2. Run the Python Script

```bash
python mean_filter.py
```

### 3. Output

The program will generate:

```
output.png
```

which contains the **filtered (blurred) image**.

---

## Applications of Mean Filter

* Image smoothing
* Noise reduction
* Preprocessing for computer vision tasks
* Removing small intensity variations

---

## Author

Implementation of **Mean Filter using Python and OpenCV** for understanding **Spatial Domain Image Processing**.

---
