# CV Mentor (Free Version)

A free classroom app for the 5-class Computer Vision course with Python and OpenCV.
It needs no AI service and no API key. It shows lessons, labs, and quizzes, and saves student feedback on your own computer.

## Folder contents

- `app.py`: the app
- `quizzes.json`: quiz questions and answers for each class
- `content/class1.md` to `class5.md`: lessons and labs
- `feedback.csv`: created automatically when students submit feedback

## Setup (once per lab PC)

1. Install Python 3.10 or later from python.org.
2. Open a terminal in this folder and run:

```bash
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac or Linux
pip install streamlit opencv-python numpy
```

## Run the app

```bash
streamlit run app.py
```

Your browser opens the app at http://localhost:8501. On the lab network, students can open it at `http://<teacher-PC-IP>:8501` if you start it with `streamlit run app.py --server.address 0.0.0.0`.

## Teacher workflow

1. Before each class, open the lesson in the app and check the lab.
2. After each class, open `feedback.csv` in Excel or Google Sheets to see pace and difficulty.
3. Use the feedback to adjust the next `content/classN.md` file. Ask Claude Pro (chat, not API) to help rewrite it, then paste the result back in.
4. Add or edit quiz questions in `quizzes.json`. Keep the format the same.

## Privacy

- Feedback contains only class number, pace, least clear topic, and a free-text comment. Ask students not to write names.
- Keep `feedback.csv` on the teacher's PC and delete it at the end of the course if you no longer need it.
