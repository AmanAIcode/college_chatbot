from flask import Flask, render_template, request, jsonify
import os, subprocess, sys
from model import get_reply

app = Flask(__name__, template_folder="templates", static_folder="static")

# ---------------------------------------------------------
# CLEANING USING C + PYTHON FALLBACK
# ---------------------------------------------------------

CLEAN_EXE = os.path.join(os.getcwd(), "clean_input")
if sys.platform.startswith("win"):
    CLEAN_EXE += ".exe"
def clean_input_with_c(text):
    """Runs C program to clean input or falls back to Python regex."""
    try:
        result = subprocess.run([CLEAN_EXE, text], capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except:
        import re
        cleaned = re.sub(r'[^0-9a-zA-Z ]+', '', text).lower()
        return cleaned


# ---------------------------------------------------------
# GREETINGS
# ---------------------------------------------------------

greeting_inputs = [
    "hi", "hii", "hello", "hey", "hy", "good morning",
    "good evening", "good night", "how are you", "whats up", "namaste"
]

greeting_responses = [
    "Hello! How can I assist you today?",
    "Hi there! Need help with something at RVIT?",
    "Greetings! How may I support you?",
    "Hello! I am RV NEXUS, your college assistant.",
    "Hey! What information can I help you find?"
]

def check_greeting(text):
    """Checks if the message is a greeting."""
    text = text.lower()
    for g in greeting_inputs:
        if g in text:
            import random
            return random.choice(greeting_responses)
    return None


# ---------------------------------------------------------
# RVIT FAQ DATABASE
# ---------------------------------------------------------

faq_answers = {
    "college timings":
        "College timings are 9:30 AM to 4:05 PM. Short break: 11:10–11:20 AM. Lunch: 1:00–1:50 PM.",

    "placement":
        "Placement is overall good. The highest package last year was 10 LPA.",

    "director of btech":
        "The Director of B.Tech is Mr. Nitin Agarwal.",

    "hod first year cse":
        "The HOD of First Year CSE is Dr. Ashutosh Kansal.",

    "hod second year cse":
        "The HOD of Second Year CSE is Mr. Mohinder Singh.",

    "official website":
        "The official website of RVIT is www.rvit.ac.in",

    "helpline number":
        "The college helpline number is 01756 038038.",

    "admission process":
        "Eligibility: 10th + 12th passed with 60% or above for B.Tech.",

    "hostel":
        "Yes! RVIT has both boys and girls hostels. Hostel fee is ₹30,000 per term.",

    "library":
        "The college has a very good and resourceful library.",

    "wifi":
        "Yes, Wi-Fi is available throughout the campus.",

    "transport":
        "The college provides transport facility to nearby areas.",

    "managing director":
        "The Managing Director of RVIT is Mr. Sunny Deshwal.",

    "full name":
        "Full name: Ranveer Singh Institute of Technology (RVIT).",

    "established":
        "RV Institute of Technology was established in 2009.",

    "college address":
        "Bijnor–Moradabad Road (SH-76), Bijnor, Uttar Pradesh – 246728.",

    "courses":
        "RVIT offers B.Tech, Polytechnic, BBA, BCA, B.Pharma, D.Pharma."
}

def check_faq(text):
    """Checks if user text contains a known FAQ key."""
    text = text.lower()
    for key in faq_answers:
        if key in text:
            return faq_answers[key]
    return None


# ---------------------------------------------------------
# ROUTES
# ---------------------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.json.get("msg", "")

    # Clean input
    cleaned = clean_input_with_c(user_input)

    # 1st Priority → Greeting
    greet = check_greeting(cleaned)
    if greet:
        return jsonify({"response": greet})

    # 2nd Priority → FAQ Response
    faq = check_faq(cleaned)
    if faq:
        return jsonify({"response": faq})

    # 3rd Priority → AI (Model)
    response = get_reply(cleaned)
    return jsonify({"response": response})


# ---------------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)
