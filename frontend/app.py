import streamlit as st
import requests
from audiorecorder import audiorecorder
import tempfile

st.title("🎤 Voicebot Assignment Demo")

if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.answers = []
    st.session_state.greeted = None

# bot_type = st.selectbox("Choose Bot", ["renovation", "loan"])

bot_type = st.selectbox(
    "Choose Bot",
    ["None", "Renovation", "Loan"],
    index=0
)

# ⭐ ADD GREETING HERE
if bot_type != "None" and st.session_state.greeted != bot_type:

    if bot_type == "Renovation":
        greeting = "Hello! Welcome to Renovation Assistance Bot."

    elif bot_type == "Loan":
        greeting = "Hello! Welcome to Loan Eligibility Bot."

    st.success(greeting)

    # ⭐ Call backend TTS for greeting
    response = requests.post(
        "http://localhost:8000/tts/",
        data={"text": greeting}
    )

    if response.status_code == 200:
        audio_file = response.json()["audio_file"]
        st.audio(audio_file)

    st.session_state.greeted = bot_type


if bot_type == "None":
    st.warning("Please select a bot first.")
    st.stop()



st.write("Click to record your answer")

audio = audiorecorder("Start Recording", "Stop Recording")

if len(audio) > 0:

    # Save recorded audio temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
        f.write(audio.export().read())
        audio_path = f.name

    files = {"file": open(audio_path, "rb")}

    data = {
        "bot_type": bot_type.lower(),
        "step": st.session_state.step,
        "answers": ",".join(map(str, st.session_state.answers))
    }

    response = requests.post(
        "http://localhost:8000/process/",
        files=files,
        data=data
    )

    res = response.json()

    st.write("📝 Transcript:", res["transcript"])
    # st.audio(res["audio_file"])
    if "audio_file" in res:
        st.audio(res["audio_file"])

    if "result" in res:
        st.success(res["result"])
        st.session_state.step = 0
        st.session_state.answers = []
        st.session_state.greeted = None
    if "latency" in res:
        st.write("⏱ Latency Details:")
        st.json(res["latency"])
    else:
        st.session_state.step = res["next_step"]
        st.session_state.answers = res["answers"]
