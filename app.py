import streamlit as st
from src.puzzle_generator import generate_puzzle
from src.tracker import PerformanceTracker
from src.adaptive_engine import get_next_difficulty

st.set_page_config(
    page_title="Adaptive Math Learning",
    page_icon="🧠",
    layout="centered"
)

# -----------------------------
# INITIALIZE SESSION STATE
# -----------------------------
if "started" not in st.session_state:
    st.session_state.started = False

if "tracker" not in st.session_state:
    st.session_state.tracker = PerformanceTracker()

if "difficulty" not in st.session_state:
    st.session_state.difficulty = "easy"

if "question" not in st.session_state:
    st.session_state.question = None

if "answer" not in st.session_state:
    st.session_state.answer = None

if "start_time" not in st.session_state:
    st.session_state.start_time = None

if "user_answer" not in st.session_state:
    st.session_state.user_answer = ""

# -----------------------------
# SIDEBAR STATUS PANEL
# -----------------------------
with st.sidebar:
    st.title("📊 Session Status")
    st.write(f"**Current Difficulty:** `{st.session_state.difficulty.upper()}`")
    st.write(f"**Questions Answered:** {st.session_state.tracker.total_questions}")
    st.write(f"**Accuracy:** {round(st.session_state.tracker.get_accuracy(), 2)}%")
    st.write("---")

# -----------------------------
# MAIN TITLE
# -----------------------------
st.title("🧠 Adaptive Math Learning Prototype")

# -----------------------------
# START SESSION UI
# -----------------------------
if not st.session_state.started:
    name = st.text_input("Enter your name:")
    difficulty_choice = st.selectbox(
        "Choose starting difficulty:",
        ["easy", "medium", "hard"],
        index=0
    )

    if st.button("🚀 Start Session", use_container_width=True):
        st.session_state.started = True
        st.session_state.difficulty = difficulty_choice
        st.session_state.tracker = PerformanceTracker()

        # Generate first question
        q, a = generate_puzzle(st.session_state.difficulty)
        st.session_state.question = q
        st.session_state.answer = a
        st.session_state.start_time = st.session_state.tracker.start_timer()

        st.success(f"Session started for **{name}** at **{difficulty_choice.upper()}** level!")

    st.stop()


# -----------------------------
# QUESTION CARD
# -----------------------------
st.subheader(f"❓ Question {st.session_state.tracker.total_questions + 1}")

question_box = st.container()
with question_box:
    st.markdown(
        f"""
        <div style="
            background-color:#f2f2f2;
            padding:20px;
            border-radius:10px;
            text-align:center;
            font-size:28px;
            font-weight:bold;">
            {st.session_state.question}
        </div>
        """,
        unsafe_allow_html=True
    )

# -----------------------------
# ANSWER INPUT UI
# -----------------------------
st.session_state.user_answer = st.text_input(
    "Your Answer:",
    value=st.session_state.user_answer,
    key="answer_box"
)

submit_col, next_col = st.columns([1, 1])

submit_pressed = submit_col.button("✔ Submit", use_container_width=True)

# -----------------------------
# SUBMIT LOGIC
# -----------------------------
if submit_pressed:
    try:
        user_val = int(st.session_state.user_answer)
        is_correct = user_val == st.session_state.answer
    except:
        is_correct = False

    time_taken = st.session_state.tracker.stop_timer(st.session_state.start_time)
    st.session_state.tracker.record_result(is_correct)

    if is_correct:
        st.success(f"🎉 Correct! Time: {round(time_taken,2)} sec")
    else:
        st.error(f"❌ Incorrect. Correct answer was **{st.session_state.answer}**. Time: {round(time_taken,2)} sec")

    # update difficulty
    acc = st.session_state.tracker.get_accuracy()
    avg_t = st.session_state.tracker.get_average_time()
    st.session_state.difficulty = get_next_difficulty(st.session_state.difficulty, acc, avg_t)

    # generate next question
    next_q, next_a = generate_puzzle(st.session_state.difficulty)
    st.session_state.question = next_q
    st.session_state.answer = next_a
    st.session_state.start_time = st.session_state.tracker.start_timer()

    # clear answer field
    st.session_state.user_answer = ""
    st.rerun()


# -----------------------------
# END SESSION BUTTON
# -----------------------------
st.markdown("---")
if st.button("🏁 End Session", type="primary", use_container_width=True):
    summary = st.session_state.tracker.summary()

    st.subheader("📘 Final Summary")

    st.write(f"**Total Questions:** {summary['total_questions']}")
    st.write(f"**Correct Answers:** {summary['correct_answers']}")
    st.write(f"**Incorrect Answers:** {summary['incorrect_answers']}")
    st.write(f"**Accuracy:** {summary['accuracy']}%")
    st.write(f"**Average Time:** {summary['average_time']} sec")

    st.success(f"🎯 Recommended Next Level: **{st.session_state.difficulty.upper()}**")

