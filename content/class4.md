# Class 4: Contours, Webcam, and Motion

## Theory (about 20 minutes)

**Contours** are the outlines of white objects in a binary image. From a contour you can measure:
- **Area** (how much space the object covers),
- **Perimeter** (length of its outline),
- **Bounding box** (smallest rectangle around it),
- **Centroid** (its centre point).

**Video** is a sequence of frames (still pictures) shown quickly. A webcam gives you a new frame many times per second.

**Motion detection by frame differencing.** Compare each frame with the previous one. Pixels that changed are probably moving objects. This is simple, fast, and needs no AI model.

**Limits:** lighting changes, shadows, and camera shake can all cause false motion alerts.

**Check yourself:** Why would a sudden change in sunlight cause false motion alerts?

## Lab 4: Count objects and detect motion (about 35 minutes)

### Part A: Count objects by contour

Save this as `lab4a.py`. Use a photo of separate objects on a plain background, named `objects.jpg`.

```python
import cv2

img = cv2.imread("objects.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, mask = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

count = 0
for c in contours:
    if cv2.contourArea(c) < 200:       # ignore tiny specks
        continue
    count += 1
    x, y, w, h = cv2.boundingRect(c)
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

cv2.putText(img, f"Objects: {count}", (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
cv2.imwrite("counted.jpg", img)
print("Objects found:", count)
```

**Predict before you run:** How many objects do you expect to be counted?

### Part B: Motion detection from the webcam

Save this as `lab4b.py`. Press `q` to quit.

```python
import cv2

cap = cv2.VideoCapture(0)              # 0 = default webcam
prev = None

while True:
    ok, frame = cap.read()
    if not ok:
        break
    gray = cv2.GaussianBlur(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (21, 21), 0)

    if prev is None:
        prev = gray
        continue

    diff = cv2.absdiff(prev, gray)
    _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
    thresh = cv2.dilate(thresh, None, iterations=2)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    moving = False
    for c in contours:
        if cv2.contourArea(c) < 800:   # ignore small changes such as noise
            continue
        moving = True
        x, y, w, h = cv2.boundingRect(c)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

    cv2.putText(frame, "MOTION" if moving else "still", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255) if moving else (0, 255, 0), 2)
    cv2.imshow("Motion detector", frame)
    prev = gray

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
```

**Your tasks**
1. Change the area limit in Part A from 200 to 2000. How does the count change?
2. In Part B, wave your hand in front of the camera. Then stay still. Does the label change correctly?
3. Make the detector less sensitive by raising the 800 area limit. Explain the trade-off.

**Important:** Only record people who have given consent, and don't save or share webcam footage without permission. Do not use this to identify anyone.

**Record:** Note your counts, the parameter values you tried, and one case where the detector got it wrong.
