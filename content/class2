# Class 2: Image Manipulation

## Theory (about 20 minutes)

**Colour spaces**
- **BGR** is OpenCV's default colour order.
- **Grayscale** keeps only brightness. It is simpler to process.
- **HSV** (Hue, Saturation, Value) describes colour more like humans do. It is useful for finding objects by colour, for example "all the red things".

**Geometry**
- **Resize** changes the size of an image.
- **Crop** keeps only part of an image. It is done by slicing: `img[rows, columns]`.
- **Rotate** and **flip** change the orientation.

**Thresholding** turns a grayscale image into black and white. Each pixel becomes 255 (white) if it is above a value, or 0 (black) if it is below. This is the first step in many object-finding methods.

**Check yourself:** Why does `img[50:150, 200:400]` give rows 50 to 149 and columns 200 to 399?

## Lab 2: Crop, resize, colour, and threshold (about 35 minutes)

Use `sample.jpg` from Class 1 in the same folder. Save this as `lab2.py`.

```python
import cv2

img = cv2.imread("sample.jpg")

# 1. Crop: rows 50 to 249, columns 100 to 299
crop = img[50:250, 100:300]

# 2. Resize to 300 wide and 200 high
small = cv2.resize(img, (300, 200))

# 3. Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 4. Binary threshold: pixels brighter than 127 become white
_, mask = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# 5. Draw a green rectangle and text on a copy
drawn = img.copy()
cv2.rectangle(drawn, (100, 50), (300, 250), (0, 255, 0), 2)
cv2.putText(drawn, "Lab 2", (110, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

cv2.imwrite("crop.jpg", crop)
cv2.imwrite("small.jpg", small)
cv2.imwrite("mask.jpg", mask)
cv2.imwrite("drawn.jpg", drawn)
print("All files saved.")
```

**Predict before you run:** What size will `small` have? What will `mask` look like?

**Your tasks**
1. Change the threshold value from 127 to 60, then to 200. Describe what happens to the white areas.
2. Use `cv2.THRESH_BINARY_INV` instead of `THRESH_BINARY`. What inverts?
3. Convert the image to HSV with `cv2.COLOR_BGR2HSV`. Print the HSV value of one pixel and say what each number means.

**Record:** Keep one before-and-after image pair in your notebook and explain what each step changed.
