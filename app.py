import streamlit as st
from agent_logic import InterviewPlanner, Interviewer, FeedbackAgent, detect_persona
from audiorecorder import audiorecorder
import speech_recognition as sr
import os

# ---------------------------------------------------------------
# GUARANTEED CLEANUP: Delete leftover audio on every rerun
# ---------------------------------------------------------------
if os.path.exists("voice_input.wav"):
    try:
        os.remove("voice_input.wav")
        print("CLEANUP ON START: voice_input.wav deleted")
    except:
        pass

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="AI Interview Practice Agent",
    layout="wide"
)

# ---------------- INITIALIZE AGENTS ----------------
planner = InterviewPlanner()
interviewer = Interviewer()
feedbacker = FeedbackAgent()

# ---------------- SESSION STATE --------------------
if "role" not in st.session_state:
    st.session_state.role = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "question_count" not in st.session_state:
    st.session_state.question_count = 0
if "feedback_given" not in st.session_state:
    st.session_state.feedback_given = False
if "submit_flag" not in st.session_state:
    st.session_state.submit_flag = False
if "user_triggered" not in st.session_state:
    st.session_state.user_triggered = False

# ---------------- TITLE --------------------
st.title("🤖 AI Interview Practice Partner")

# ------------------------------------------------------------------------------
# STEP 1: ROLE SELECTION (DROPDOWN + SEARCH + CUSTOM ROLE)
# ------------------------------------------------------------------------------
if st.session_state.role is None:
    st.subheader("Select your job role")

    predefined_roles = [
        "SDE Intern",
        "Software Engineer",
        "Frontend Developer",
        "Backend Developer",
        "Full Stack Developer",
        "Data Analyst",
        "Data Scientist",
        "ML Engineer",
        "AI Engineer",
        "Product Manager",
        "Cloud Engineer",
        "DevOps Engineer",
        "Cybersecurity Analyst",
        "Business Analyst",
        "UI/UX Designer"
    ]

    role = st.selectbox(
        "Choose a role",
        options=predefined_roles + ["Other (type manually)"],
        placeholder="Start typing to search a role…"
    )

    custom_role = ""
    if role == "Other (type manually)":
        custom_role = st.text_input("Enter your custom role")

    final_role = custom_role if custom_role else role

    if st.button("Start Interview"):
        if final_role.strip():
            st.session_state.role = final_role
            st.session_state.messages.append(("agent", f"Great! Let's begin your {final_role} interview."))

            first_question = planner.get_next_question(final_role, [])
            st.session_state.messages.append(("agent", first_question))
            st.session_state.question_count = 1

        st.rerun()

# ------------------------------------------------------------------------------
# STEP 2: INTERVIEW CHAT UI + VOICE INPUT + ENTER SUBMISSION
# ------------------------------------------------------------------------------
else:
    st.subheader(f"Interview for: {st.session_state.role}")

    st.write("### 🎤 Speak your answer or type below")

    # ---------------- VOICE INPUT ----------------
    audio = audiorecorder("Click to record your answer", "Recording...")
    user_answer = ""

    if len(audio) > 0:
        audio.export("voice_input.wav", format="wav")

        recognizer = sr.Recognizer()
        with sr.AudioFile("voice_input.wav") as source:
            audio_data = recognizer.record(source)

        try:
            user_answer = recognizer.recognize_google(audio_data)
            st.success(f"Detected Speech: {user_answer}")
        except:
            st.error("Could not recognize speech. Try again or type below.")

    # ---------------- TEXT INPUT WITH ENTER SUBMIT ----------------
    if not user_answer:

        def trigger_submit():
            st.session_state.submit_flag = True
            st.session_state.user_triggered = True

        user_answer = st.text_input(
            "Or type your answer here:",
            key="text_answer",
            on_change=trigger_submit
        )

    # ---------------- SEND BUTTON OR ENTER KEY ----------------
    send_clicked = st.button("Send")

    if send_clicked or st.session_state.get("user_triggered"):
        st.session_state.user_triggered = False

        if user_answer.strip():

            # Cleanup audio after every answer
            if os.path.exists("voice_input.wav"):
                try:
                    os.remove("voice_input.wav")
                    print("DELETED: voice_input.wav")
                    st.info("Audio deleted for privacy ✔️")
                except:
                    pass

            # Save message
            st.session_state.messages.append(("user", user_answer))
            persona = detect_persona(user_answer)

            # If feedback already provided
            if st.session_state.feedback_given:
                st.rerun()

            # End after 6 questions
            if st.session_state.question_count >= 6:

                # Pre-feedback cleanup
                if os.path.exists("voice_input.wav"):
                    try:
                        os.remove("voice_input.wav")
                        print("Pre-feedback cleanup: voice_input.wav deleted")
                    except:
                        pass

                feedback = feedbacker.generate_feedback(st.session_state.messages)
                st.session_state.messages.append(("agent", feedback))
                st.session_state.feedback_given = True

                # FINAL DELETE
                if os.path.exists("voice_input.wav"):
                    try:
                        os.remove("voice_input.wav")
                        print("FINAL DELETE: voice_input.wav")
                        st.info("Final audio deleted ✔️")
                    except:
                        pass

                st.rerun()

            # Continue interview
            next_question = interviewer.analyze_and_ask(
                user_answer,
                st.session_state.role,
                persona
            )
            st.session_state.messages.append(("agent", next_question))
            st.session_state.question_count += 1

            st.rerun()

# ------------------------------------------------------------------------------
# STEP 3: DISPLAY CONVERSATION HISTORY
# ------------------------------------------------------------------------------
st.write("---")
st.subheader("Conversation")

for speaker, message in st.session_state.messages:
    if speaker == "user":
        st.markdown(f"🧑 **You:** {message}")
    else:
        st.markdown(f"🤖 **Agent:** {message}")
