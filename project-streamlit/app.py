import streamlit as st
import random

# 1. Page Setup
st.set_page_config(
    page_title="BoostBrain",
    page_icon="🧠",
    layout="wide"
)

# 2. Memory (Session State)
if "score" not in st.session_state:
    st.session_state.score = 0

if "total" not in st.session_state:
    st.session_state.total = 0

if "question" not in st.session_state:
    a = random.randint(1, 20)
    b = random.randint(1, 20)
    st.session_state.question = (a, b)
    st.session_state.answer = a + b

# 3. App Header
st.title("🧠 BoostBrain")
st.subheader("Train Your Mind, Unlock Your Potential!")
st.write("Improve your memory, intelligence and logical thinking.")

st.divider()

# 4. Dashboard
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🏆 Total Score", st.session_state.score)

with col2:
    st.metric("📝 Questions Attempted", st.session_state.total)

with col3:
    accuracy = (
        (st.session_state.score / st.session_state.total) * 100
        if st.session_state.total > 0 else 0
    )
    st.metric("🎯 Correct Answers", f"{accuracy:.0f}%")

st.divider()

# 5. Brain Training Games
st.header("🚀 Choose Your Brain Training")

game = st.selectbox(
    "Select a game",
    ["Math Challenge", "Memory Challenge", "Logic Challenge"]
)

# 6. Game Section
if game == "Math Challenge":

    st.subheader("🔢 Math Challenge")

    a, b = st.session_state.question

    st.write(f"### What is {a} + {b}?")

    with st.form("math_form"):
        user_answer = st.number_input(
            "Enter your answer",
            step=1
        )
        submitted = st.form_submit_button("Submit Answer")

    if submitted:
        st.session_state.total += 1

        if user_answer == st.session_state.answer:
            st.session_state.score += 1
            st.success("🎉 Correct! Excellent work!")
        else:
            st.error(
                f"Incorrect! The correct answer is "
                f"{st.session_state.answer}"
            )

        a = random.randint(1, 20)
        b = random.randint(1, 20)

        st.session_state.question = (a, b)
        st.session_state.answer = a + b

        if st.button("Next Question"):
            st.rerun()

elif game == "Memory Challenge":

    st.subheader("🧠 Memory Challenge")

    if "memory_number" not in st.session_state:
        st.session_state.memory_number = random.randint(1000, 9999)

    st.write("Remember this number:")
    st.title(str(st.session_state.memory_number))

    with st.form("memory_form"):
        memory_answer = st.text_input("Enter the number")
        memory_submit = st.form_submit_button("Check Memory")

    if memory_submit:
        if memory_answer == str(st.session_state.memory_number):
            st.success("Amazing memory! 🎉")
            st.session_state.score += 1
        else:
            st.error("Try again! Keep training your brain.")

        st.session_state.memory_number = random.randint(1000, 9999)
        st.session_state.total += 1

elif game == "Logic Challenge":

    st.subheader("🧩 Logic Challenge")

    st.write("What comes next in this sequence?")

    st.title("2, 4, 8, 16, ?")

    answer = st.radio(
        "Choose your answer",
        [20, 24, 32, 36]
    )

    if st.button("Submit Logic Answer"):
        st.session_state.total += 1

        if answer == 32:
            st.success("Correct! You are a logical thinker! 🎉")
            st.session_state.score += 1
        else:
            st.error("Incorrect! The correct answer is 32.")

# 7. Footer
st.divider()

if st.button("🔄 Reset Progress"):
    st.session_state.score = 0
    st.session_state.total = 0
    st.rerun()

st.caption("BoostBrain © 2026 | Train Your Mind Every Day 🧠")