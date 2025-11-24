# 📘 README.md — AI Interview Practice Partner

## 🤖 AI Interview Practice Partner  
Submission for **Eightfold Agentic AI Internship Assignment**  
Author: **Keshav Sharma**

---

## 🎯 Overview

The **AI Interview Practice Partner** is a multi-agent conversational system designed to simulate realistic interview experiences for any job role.  
It supports **voice-based and chat-based interaction**, adapts to user persona, and provides **structured final interview feedback**.

This project fully complies with the requirements mentioned in the Eightfold assignment PDF.

---

## 🧠 Core Features

### ✔ Multi-Agent System
1. **InterviewPlanner Agent**  
   - Generates the opening interview question  
   - Plans the flow based based on selected job role  

2. **Interviewer Agent**  
   - Evaluates answers  
   - Asks follow-up questions  
   - Adapts tone and complexity based on detected persona  

3. **FeedbackAgent**  
   - Provides structured final feedback  
   - Scores: Technical / Communication / Clarity / Confidence  
   - Lists strengths, weaknesses, and improvement tips  

4. **Persona Detection**  
   Detects the user's communication style:  
   - CONFUSED  
   - EFFICIENT  
   - CHATTY  
   - EDGE-CASE  
   - NORMAL  

---

## 🎤 Interaction Modes

### 🎙️ Voice Mode (Preferred)
- Click record button  
- Speak into the microphone  
- Speech → text conversion  
- Audio file **auto-deleted** after each transcription  

### 💬 Chat Mode (Optional)
- Type your answer  
- Press **Enter** or **Send**  

Both modes follow the same interview flow.

---

## 🔐 Privacy Handling

This system follows strict privacy rules:  
- Audio file (`voice_input.wav`) is **never stored** permanently  
- Deleted after every transcription  
- Deleted after every question  
- Deleted after generating feedback  
- Deleted on app refresh or restart  

---

## ⚙️ Tech Stack

- Python  
- Streamlit  
- Google Gemini 2.5 Flash Model  
- SpeechRecognition  
- audiorecorder  
- pydub  
- dotenv  

---

## 📁 Project Structure

INTERVIEW_AGENT/
│── app.py # Main Streamlit application
│── agent_logic.py # Multi-agent logic
│── prompts.py # Prompts for each agent
│── .env # API key (not committed)
│── requirements.txt # Dependencies
│── check_models.py # Optional model checker
│── pycache/ # Auto-generated

---

## 🚀 How to Run the Project

### 1. Install dependencies
pip install -r requirements.txt

### 2. Create a `.env` file
GEMINI_API_KEY=your_api_key_here

### 3. Run the Streamlit application
streamlit run app.py

---

## 📝 Usage Guide

### Step 1 — Select Job Role  
Type any job role (e.g., SDE Intern, Data Analyst).  
The **Planner Agent** generates the first question.

### Step 2 — Answer (Voice or Chat)  
- Speak using microphone  
- Or type your answer and press **Enter**

The **Interviewer Agent** analyzes your answer and asks the next question.

### Step 3 — Final Feedback  
After 6 Q&A cycles, the **FeedbackAgent** provides:  
- Scores  
- Strengths  
- Weaknesses  
- Improvement tips  

---

## 📽 Recommended Demo Flow (10 Minutes)

1. Introduce the project  
2. Explain multi-agent architecture  
3. Show job-role selection  
4. Demo voice input  
5. Demo chat input  
6. Show persona changes  
7. Show final feedback  
8. Demonstrate audio auto-deletion  
9. End with summary  

---

## 🏁 Conclusion

This project demonstrates:  
- Agentic reasoning  
- Multi-agent orchestration  
- Voice + chat interaction  
- Persona-aware question flow  
- Full privacy handling  
- System design aligned with Eightfold expectations  

You are now ready to submit.
