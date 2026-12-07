# Class 1: Foundations

## Theory (about 20 minutes)

**What is computer vision?** It is how a computer gets useful information from images and videos. Examples: a phone unlocking with a camera, a traffic camera counting cars, a scanner reading a document.

**How a digital image is stored**
- An image is a grid of **pixels** (tiny dots of colour).
- **Resolution** is the number of pixels, for example 640 × 480 (width × height).
- A **grayscale** image has one value per pixel (0 is black, 255 is white).
- A **colour** image has three values per pixel: Red, Green, and Blue (RGB).
- **OpenCV** stores colours in the order **Blue, Green, Red (BGR)**. This surprises many beginners.

**Check yourself:** If an image is 480 rows by 640 columns, how many pixels does it have? (Answer: 480 × 640 = 307,200.)

## Lab 1: Read, show, save, and inspect an image (about 35 minutes)

**Step 0: Setup check.** Open a terminal in the lab folder and run:

```bash
pip install opencv-python numpy
python -c "import cv2; print(cv2.__version__)"
```

If you see a version number (for example 4.x), your setup works.

**Step 1:** Put any photo in the same folder and name it `sample.jpg`.

**Step 2:** Save this as `lab1.py` and run it with `python lab1.py`.

```python
import cv2

img = cv2.imread("sample.jpg")          # load the image
print("Shape (height, width, channels):", img.shape)
print("Top-left pixel (B, G, R):", img[0, 0])
print("Data type:", img.dtype)

cv2.imshow("My image", img)             # show it in a window
cv2.waitKey(0)                          # press any key to close
cv2.destroyAllWindows()

cv2.imwrite("copy.jpg", img)            # save a copy
print("Saved copy.jpg")
```

**Predict before you run:** What will `img.shape` print for a 480 × 640 photo?

**Your tasks**
1. Change the pixel you print to the centre of the image. Use `img[height // 2, width // 2]`.
2. Convert the image to grayscale with `cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)`. Print its shape. What changed?

**If `cv2.imshow` does not open a window on your PC,** skip the window and open `copy.jpg` from your file browser instead.

**Record:** Write the aim, the code, the printed output, and one sentence of what you learned in your lab notebook.

