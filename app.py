import csv
import json
import os
from datetime import datetime

import streamlit as st

st.set_page_config(page_title="CV Mentor (Free)", page_icon="👁️")

BASE = os.path.dirname(os.path.abspath(__file__))
FEEDBACK_FILE = os.path.join(BASE, "feedback.csv")

def find_file(name):
    """Find a file anywhere in the project folder, ignoring upper/lower case."""
    target = name.lower()
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in ("venv", ".git", "__pycache__")]
        for f in files:
            if f.strip().lower() == target:
                return os.path.join(root, f)
    return None


def all_project_files():
    found = []
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in ("venv", ".git", "__pycache__")]
        for f in files:
            found.append(os.path.relpath(os.path.join(root, f), BASE))
    return sorted(found)


quiz_path = find_file("quizzes.json")
if quiz_path is None:
    st.error("quizzes.json is missing from the project. Please upload it next to app.py.")
    st.stop()
with open(quiz_path, encoding="utf-8") as f:
    QUIZZES = json.load(f)


def load_lesson(n):
    path = find_file(f"class{n}.md")
    if path is None:
        return (f"**Lesson file `class{n}.md` was not found.**\n\n"
                "Please upload it into the `content` folder of the project.\n\n"
                "Files the app can see right now:\n\n"
                + "\n".join(f"- `{p}`" for p in all_project_files()))
    with open(path, encoding="utf-8") as f:
        return f.read()


def save_feedback(row):
    is_new = not os.path.exists(FEEDBACK_FILE)
    with open(FEEDBACK_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["time", "class", "pace", "least_clear", "want_more"])
        writer.writerow(row)


st.title("CV Mentor: Computer Vision with Python & OpenCV")

class_no = st.sidebar.selectbox("Choose your class", [1, 2, 3, 4, 5],
                                format_func=lambda n: f"Class {n}")
st.sidebar.caption("Students: read the lesson, do the lab, then take the quiz "
                   "and send feedback.")

tab_lesson, tab_quiz, tab_feedback = st.tabs(["Lesson & lab", "Quiz", "Feedback"])

with tab_lesson:
    st.markdown(load_lesson(class_no))

with tab_quiz:
    questions = QUIZZES[str(class_no)]
    with st.form(f"quiz_{class_no}"):
        chosen = []
        for i, q in enumerate(questions):
            chosen.append(st.radio(f"{i + 1}. {q['q']}", q["options"],
                                   index=None, key=f"quiz_{class_no}_{i}"))
        submitted = st.form_submit_button("Check answers")
    if submitted:
        score = 0
        for i, q in enumerate(questions):
            correct = q["options"][q["answer"]]
            if chosen[i] == correct:
                score += 1
                st.success(f"Q{i + 1}: Correct.")
            else:
                st.error(f"Q{i + 1}: The answer is '{correct}'. {q['explain']}")
        st.info(f"Your score: {score} out of {len(questions)}")

with tab_feedback:
    st.write("Two minutes after each class. Your answers decide what we improve next. "
             "Please don't write your name.")
    with st.form(f"feedback_{class_no}"):
        pace = st.radio("How was the pace?", ["Too slow", "Right", "Too fast"],
                        horizontal=True)
        least_clear = st.selectbox("What was least clear?",
                                   ["Theory", "A code step", "The lab task", "Nothing"])
        want_more = st.text_area("One thing you want more of")
        if st.form_submit_button("Submit feedback"):
            save_feedback([datetime.now().isoformat(timespec="minutes"),
                           class_no, pace, least_clear, want_more])
            st.success("Thank you! Your feedback will shape the next class.")
