# Class 3: Filtering and Edges

## Theory (about 20 minutes)

**Kernels and convolution.** A kernel is a small grid of numbers that slides over the image. At each position it combines neighbouring pixels into one new pixel. Different kernels do different jobs.

**Smoothing (blurring)**
- **Mean blur** averages neighbours. It is simple but blurs edges.
- **Gaussian blur** weights nearby pixels more. It reduces fine noise smoothly.
- **Median blur** takes the middle value of the neighbourhood. It is best for salt-and-pepper noise (random black and white dots).

**Edges.** An edge is where brightness changes sharply. **Canny edge detection** finds edges in several steps and needs two threshold values.

**Morphology** works on binary (black and white) images:
- **Erosion** shrinks white areas.
- **Dilation** grows white areas.
- **Opening** (erosion, then dilation) removes small white specks.
- **Closing** (dilation, then erosion) fills small black holes.

**Check yourself:** Which filter would you use first on a photo with many random white dots? Why?

## Lab 3: Compare filters and find edges (about 35 minutes)

Save this as `lab3.py`. Use any photo as `noisy.jpg`. If you don't have a noisy photo, add noise by taking a photo in dim light.

```python
import cv2
import numpy as np

img = cv2.imread("noisy.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

mean = cv2.blur(img, (5, 5))
gauss = cv2.GaussianBlur(img, (5, 5), 0)
median = cv2.medianBlur(img, 5)

# Canny edges: two thresholds control sensitivity
edges = cv2.Canny(gray, 100, 200)

# Morphology on the edge image
kernel = np.ones((3, 3), np.uint8)
dilated = cv2.dilate(edges, kernel, iterations=1)
eroded = cv2.erode(edges, kernel, iterations=1)

cv2.imwrite("mean.jpg", mean)
cv2.imwrite("gauss.jpg", gauss)
cv2.imwrite("median.jpg", median)
cv2.imwrite("edges.jpg", edges)
cv2.imwrite("dilated.jpg", dilated)
cv2.imwrite("eroded.jpg", eroded)
print("Saved filter and edge images.")
```

**Predict before you run:** Which blur will keep edges sharpest?

**Your tasks**
1. Change the Canny thresholds to `(50, 150)` and then `(200, 300)`. Count how many edges appear in each result.
2. Change the blur kernel from `(5, 5)` to `(15, 15)`. Describe the effect on detail.
3. Compare `median.jpg` with `mean.jpg` in the dots area. Which removes the dots better?

**Record:** Make a table with the filter, the parameter you changed, and what you observed.
