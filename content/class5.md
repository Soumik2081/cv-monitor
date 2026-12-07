# Class 5: Applied Vision, Ethics, and Review

## Theory (about 20 minutes)

**Classical vs. AI-based vision**
- **Classical methods** (what we used in Classes 1 to 4) follow rules you write, such as thresholds and filters. They are easy to explain, but they break when lighting or backgrounds change.
- **AI-based methods** learn from many labelled examples. A model is trained on images with labels, then tested on new images. Tasks include:
  - **Classification:** "What is in this image?"
  - **Object detection:** "Where are the objects, and what are they?" (Output: boxes with labels and confidence scores.)
  - **Segmentation:** "Which pixels belong to which object?"

**Confidence scores** show how sure a model is. A score of 90% can still be wrong, so always check results.

**Responsible use**
- **Privacy and consent:** people in images have rights. Use permitted images only.
- **Bias:** a model trained on unbalanced data can work badly for some groups.
- **Limits:** report where your method fails, such as in poor light or with blur.
- **Avoid** projects that identify, rank, or decide things about people.

**Check yourself:** A detector says "dog" with 60% confidence. What should you do before trusting it?

## Lab 5: Mini-project kickoff and review (about 35 minutes)

**Part A: Pick a project (individual or pair).** Choose one and write a one-paragraph plan:
- **Smart document scanner:** find the page edges and crop the page.
- **Colour-based object finder:** find objects in a chosen HSV colour range and draw boxes around them.
- **Road-lane edge demo:** show edges on sample road images and discuss the limits.
- **Waste segregation prototype:** sort a small, curated set of images into categories and report the dataset limits.

**Part B: Starter code for the colour-based object finder.** Save as `project_colour.py` and use `objects.jpg` or your own sample.

```python
import cv2
import numpy as np

img = cv2.imread("objects.jpg")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Lower and upper HSV limits for one colour. Adjust these for your objects.
lower = np.array([35, 80, 80])     # green-ish
upper = np.array([85, 255, 255])

mask = cv2.inRange(hsv, lower, upper)
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for c in contours:
    if cv2.contourArea(c) > 300:
        x, y, w, h = cv2.boundingRect(c)
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

cv2.imwrite("project_result.jpg", img)
cv2.imwrite("project_mask.jpg", mask)
print("Done. Check project_result.jpg")
```

**Your tasks**
1. Change the HSV range until only one colour is detected. Record the values you used.
2. Write three lines in your notebook: what the project does, one case where it fails, and one responsible-use point.

**Part C: Test preparation.** Work through the three quiz questions of each class again, then take the test your teacher announces.

**Record:** Your project plan, the result image, and your limitations note go in your portfolio.
