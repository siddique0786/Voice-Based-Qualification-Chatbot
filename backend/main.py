from fastapi import FastAPI, UploadFile, Form
import shutil
from asr import speech_to_text
from tts import text_to_speech
from logic import get_questions, evaluate
import os
from difflib import SequenceMatcher

app = FastAPI()

os.makedirs("audio", exist_ok=True)


def fuzzy_match(word, choices, threshold=0.7):
    return any(SequenceMatcher(None, word, c).ratio() > threshold for c in choices)

def normalize_answer(text):

    text = text.lower().strip()

    words = text.split()

    yes_words = ["yes", "yeah", "yep", "sure", "correct", "haan", "ha", "han"]
    no_words = ["no", "nope", "not", "nahi", "nahin", "na"]

    # Check each word with fuzzy match
    for word in words:
        if fuzzy_match(word, yes_words):
            return True

        if fuzzy_match(word, no_words):
            return False

    return False


@app.post("/process/")
async def process_audio(
    file: UploadFile,
    bot_type: str = Form(...),
    step: int = Form(...),
    answers: str = Form("")
):

    audio_path = f"audio/{file.filename}"

    with open(audio_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    transcript = speech_to_text(audio_path).lower()

    # Convert transcript → boolean answer
    answer_bool = normalize_answer(transcript)

    # Convert previous answers
    answers_list = [a == "True" for a in answers.split(",") if a]

    # Store answer only after first question
    if step > 0:
        answers_list.append(answer_bool)

    questions = get_questions(bot_type)

    # ✅ Ask next question
    if step < len(questions):

        response_text = questions[step]
        audio_file = text_to_speech(response_text)

        return {
            "transcript": transcript,
            "next_step": step + 1,
            "answers": answers_list,
            "response_text": response_text,
            "audio_file": audio_file
        }

    # ✅ Final evaluation
    result, response_text = evaluate(bot_type, answers_list)

    # ⭐ Speak BOTH result + explanation
    full_text = f"{result}. {response_text}"
    audio_file = text_to_speech(full_text)

    return {
        "transcript": transcript,
        "result": result,
        "response_text": response_text,
        "audio_file": audio_file
    }


@app.post("/tts/")
async def speak_text(text: str = Form(...)):
    audio_file = text_to_speech(text)

    return {
        "audio_file": audio_file
    }



# @app.post("/process/")
# async def process_audio(
#     file: UploadFile,
#     bot_type: str = Form(...),
#     step: int = Form(...),
#     answers: str = Form("")
# ):

#     audio_path = f"audio/{file.filename}"

#     with open(audio_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     transcript = speech_to_text(audio_path).lower()

#     # ✅ Convert transcript → boolean answer
#     answer_bool = normalize_answer(transcript)

#     # Convert previous answers back to bool list
#     answers_list = [a == "True" for a in answers.split(",") if a]

#     # Append new answer
#     answers_list.append(answer_bool)

#     questions = get_questions(bot_type)

#     # Convert previous answers
#     answers_list = [a == "True" for a in answers.split(",") if a]

#     # Store new answer ONLY if this is not first greeting step
#     if step > 0:
#         answers_list.append(answer_bool)

#     # If still questions remaining → ask next
#     if step < len(questions):

#         response_text = questions[step]
#         audio_file = text_to_speech(response_text)

#         return {
#             "transcript": transcript,
#             "next_step": step + 1,
#             "answers": answers_list,
#             "response_text": response_text,
#             "audio_file": audio_file
#         }

#     # FINAL evaluation
#     result, response_text = evaluate(bot_type, answers_list)
#     audio_file = text_to_speech(response_text)

#     return {
#         "transcript": transcript,
#         "result": result,
#         "response_text": response_text,
#         "audio_file": audio_file
#     }