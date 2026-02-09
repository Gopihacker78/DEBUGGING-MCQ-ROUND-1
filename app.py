import streamlit as st
import time
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="DEBUGGING MCQ", layout="centered")
QUIZ_DURATION = 30 * 60
ADMIN_PASSWORD = "sss555"

st.markdown("""
<style>
body { background:#f4f6fb; }
.card {
    background:white;
    padding:15px;
    margin-bottom:15px;
    border-radius:10px;
    box-shadow:0 4px 10px rgba(0,0,0,.1);
}
.timer {
    background:#ffe6e6;
    padding:10px;
    border-radius:8px;
    text-align:center;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

defaults = {
    "started": False,
    "submitted": False,
    "start_time": None,
    "answers": {},
    "force_submit": False,
    "score": 0
}

for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

st.markdown("""
<h2 style='
    text-align:center;
    font-size:24px;
    font-family: "Georgia", "Times New Roman", serif;
    letter-spacing: 1.5px;
    color: #9B111E;
'>
SSS COLLEGE OF ARTS, SCIENCE AND MANAGEMENT - ARCOT
</h2>
""", unsafe_allow_html=True)

st.markdown("""
<h2 style="
    text-align:center;
    color:#5E17EB;
    letter-spacing:3px;
    font-weight:700;
    margin-top:10px;
    margin-bottom:5px;
">
TECHZENITH’2k26
</h2>
""", unsafe_allow_html=True)

st.markdown("""
<h2 style='
    text-align:center;
    font-size:27px;
    font-weight: 800;
    background: linear-gradient(90deg, #FF0080, #7928CA);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
'>
TECHNICAL EVENT
</h2>
""", unsafe_allow_html=True)

st.markdown(
    "<h3 style='text-align: center; color: #008000;'>PG Department of Computer Science</h3>",
    unsafe_allow_html=True
)

st.markdown("""
<h2 style='
    text-align: center;
    color: #5135B9;
    font-weight: 800;
    text-shadow: 0 0 8px #FF4B4B, 0 0 16px #FF0000;
'>
DEBUGGING ROUND - 1
</h2>
""", unsafe_allow_html=True)

st.caption(
    "**Instructions:** Do not refresh or switch tabs. "
    "If you do, the MCQs will be auto-submitted."
)

st.components.v1.html("""
<script>
document.addEventListener("visibilitychange", function () {
    if (document.hidden) {
        window.location.href = "?autosubmit=true";
    }
});
</script>
""", height=0)

if "autosubmit" in st.query_params:
    st.session_state.force_submit = True

st.sidebar.title("Admin")
pwd = st.sidebar.text_input("Password", type="password")

if pwd == ADMIN_PASSWORD:
    st.sidebar.success("Admin Access")
    try:
        df = pd.read_csv("results.csv")
        st.subheader("Score Board")
        st.dataframe(df.sort_values("Score", ascending=False))
    except:
        st.info("No results yet")

if not st.session_state.started:
    st.subheader("Student Details")
    name = st.text_input("Name")
    college = st.text_input("College")

    if st.button("Start Quiz"):
        if not name.strip() or not college.strip():
            st.error("Name & College are required")
        else:
            st.session_state.started = True
            st.session_state.start_time = time.time()
            st.session_state.end_time = st.session_state.start_time + QUIZ_DURATION
            st.session_state.name = name
            st.session_state.college = college



elif not st.session_state.submitted:

    questions = [
        {"q": "1)40 men can cut 60 trees in 8 hrs. If 8 men leave the job, how many trees will be cut in 12 hrs?",
         "o": ["72 trees", "74 trees", "68 trees", "70 trees"], "a": "72 trees"},
        {"q": "2)Find the wrong number in the series: 1 2 8 24 120 720 5040",
         "o": ["8", "120", "24", "720"], "a": "8"},
        {"q":"3)Find the octal value if equivalent of the binary number  1101010111001111 is _____________",
         "o":["152181","153182","152781","152717"],"a":"152717"},
        {"q":"4)B is sister of A. A is father of C, C is brother of D, How is D related to B ?",
         "o":["Aunt","Nephew","Uncle","Data inadequate"],"a":"Data inadequate"},
        {"q":"5)In a certain code language the word 'PUBLISHED' be written as 'DBUSILEHP'. How will the word 'NUMERICAL' be written in that code language ?",
         "o":["LMUIREACN","LNUIRFACN","MLUIREANL","LUNIRECAN"],"a":"LMUIREACN"},
        {"q":"6)If Y=50 and AT=42 then CAT wil be equal to ___________",
         "o":["39","49","48","58"],"a":"48"},
        {"q":"7)A is taller than B but shoter than C, D is shorter than E & E is not as tall as B. Who should be in the middle if they stand in a row according to height.",
         "o":["A","B","C","D"],"a":"B"},
        {"q":"8)Arrange the given words in alphabetical order R tick the one that comes in the middle.",
         "o":["Evulation","Exchangeable","Exchequee","Execrate"],"a":"Execrate"},
        {"q":"9)The cistern is normally filled in 10 hrs. Due to its leakage it takes 2 hrs extra. If the cistern is full, the leak will empty the tank in?",
         "o":["50 hrs","60 hrs","40 hrs","30 hrs"],"a":"60 hrs"},
        {"q":"10)If 20 notebooks cost Rs.350. What do 29 cost?",
         "o":["Rs.507.50","Rs.501.75","Rs.506.50","Rs.503.25"],"a":"Rs.507.50"},
        {"q":"11)What is the mean proporiton of 0.32 & 0.02 ?",
         "o":["0.8","0.08","0.008","8"],"a":"0.08"},
        {"q":"12)A sum of Rs.1500 is lent at 4% per annum. Find the simple interest for 4 years.",
         "o":["Rs.240","Rs.280","Rs.300","Rs.320"],"a":"Rs.240"},
        {"q":"13)Find the greatest number which when subtracted from 3000 is exactly divisible by 7, 11,13.",
         "o":["1799","1800","1801","1999"],"a":"1999"},
        {"q":"14)The present ages of vikas & vishal are in the ration 15:8. After ten years, their ages will be in the ratio 5:3. Find their present ages.",
         "o":["60,32","70,30","32,72","20,60"],"a":"60,32"},
        {"q":"15)The cost of a bike last year was Rs.19000, Its costs this year is Rs.17000. Find the percentage of decrease in its cost.?",
         "o":["10%","10.5%","12%","12.5%"],"a":"10.5%"},
        {"q":"16)Which loop exectute atleast once?",
         "o":["for","while","do while","continue"],"a":"do while"},
        {"q":"17)What is the size of turbo C/C++ compiler is?",
         "o":["16 Bit","32 Bit","64 Bit","128 Bit"],"a":"16 Bit"},
        {"q":"18)C++ is a ________________ language?",
         "o":["Object Oriented Programming","Semi Object Oriented Programming","Procedural or programming","Structured programming"],"a":"Semi Object Oriented Programming"},
        {"q":"19)Which loop is Fastest in C++?",
         "o":["for","while","do while","All same"],"a":"All same"},
        {"q":"20)Which the key used for trace the statement or debug in a C program?",
         "o":["F1","F9","F11","F7"],"a":"F7"},
        {"q":"21)Which shortcut key is used to find the next error?",
         "o":["Alt+F7","Alt+F8","Ctrl+F8","Ctrl+F7"],"a":"Alt+F8"},
        {"q":"22)Which interface is used to store object in JAVA?",
         "o":["Serializable","Cloneable","Comparable","Runnable"],"a":"Serializable"},
        {"q":"23)Which following statement is TRUE?",
         "o":["JVM dep","JDK indep","Bytecode indep","JRE indep"],"a":"Bytecode indep"},
        {"q":"24)Which method is used to prevent overriding?",
         "o":["Finally","Finalize","Final","Static"],"a":"Final"},
        {"q":"25)Which method is used for Garbage collector?",
         "o":["Finally","Final","Finalize","Destroy"],"a":"Finalize"},
        {"q":"26)Which shortcut key is used permanently exists the python shell?",
         "o":["Ctrl+Q","Ctrl+D","Ctrl+Z","Ctrl+F5"],"a":"Ctrl+Q"},
        {"q":"27)Who developed the python programming language?",
         "o":["Guido van Rossum","James Gosling","Dennis Ritchie","Bjarne Stroustrup"],"a":"Guido van Rossum"},
        {"q":"28)Expand CSV?",
         "o":["Comma Separated Values","Common Standard Values","Computer System Variables","Control System Variables"],"a":"Comma Separated Values"},
        {"q":"29)Which python library is commonly used to read CSV files?",
         "o":["pandas","numpy","matplotlib","scipy"],"a":"pandas"},
        {"q":"30)What is the size of float datatype in python?",
         "o":["24 bits","24 bytes","28 bytes","28 bits"],"a":"24 bytes"}
    ]
    st.markdown("""
    <style>
    .timer {
        text-align: center;
        font-size: 26px;
        font-weight: 700;
        color: #d32f2f;
        background: #fff3e0;
        padding: 8px;
        border-radius: 10px;
        width: 160px;
        margin: auto;
    }
    </style>
    """, unsafe_allow_html=True)

    remaining = int(st.session_state.end_time - time.time())
    if remaining < 0:
        remaining = 0

    st.components.v1.html(f"""
    <div id="timer" style="
        text-align:center;
        font-size:26px;
        font-weight:700;
        color:#d32f2f;
        background:#fff3e0;
        padding:8px;
        border-radius:10px;
        width:180px;
        margin:auto;
    ">
    ⏳ Time Left: --:--
    </div>

    <script>
    let total = {remaining};

    function updateTimer() {{
        let mins = Math.floor(total / 60);
        let secs = total % 60;
        document.getElementById("timer").innerHTML =
            "⏳ Time Left: " +
            String(mins).padStart(2,'0') + ":" +
            String(secs).padStart(2,'0');

        if (total <= 0) {{
            window.location.href = "?autosubmit=true";
        }}
        total--;
    }}

    updateTimer();
    setInterval(updateTimer, 1000);
    </script>
    """, height=120)

    for i, q in enumerate(questions):
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        prev = st.session_state.answers.get(i)
        idx = q["o"].index(prev) if prev in q["o"] else None

        st.session_state.answers[i] = st.radio(
            q["q"], q["o"], index=idx, key=f"q{i}"
        )

        st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Submit") or st.session_state.force_submit:
        score = sum(
            1 for i, q in enumerate(questions)
            if st.session_state.answers.get(i) == q["a"]
        )

        st.session_state.submitted = True
        st.session_state.score = score

        df = pd.DataFrame([{
            "Name": st.session_state.name,
            "College": st.session_state.college,
            "Score": score,
            "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }])

        try:
            old = pd.read_csv("results.csv")
            df = pd.concat([old, df], ignore_index=True)
        except:
            pass

        df.to_csv("results.csv", index=False)
        st.success(f"Submitted!")

else:
    st.error("Exam Finished")