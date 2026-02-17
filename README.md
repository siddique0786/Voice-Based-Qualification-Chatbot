# 🎙️ Voice-Based Qualification Chatbot

An AI-powered voice chatbot that qualifies users for **Home Renovation** and **Loan Eligibility** using speech recognition and automated decision logic.

This project demonstrates real-time voice interaction, conversation handling, and lead qualification logic.

---

## 🚀 Features

- 🎤 Voice-based user interaction
- 🧠 Automatic transcript cleaning and normalization
- ❓ Dynamic question flow based on selected bot type
- ✅ Lead qualification evaluation
- 🔊 Text-to-Speech response system
- ⚡ FastAPI backend
- 🐳 Docker support for deployment

---

## 📂 Project Structure

```
project-root/
│
├── main.py                # FastAPI application entry point
├── logic.py               # Qualification logic and questions
├── speech_utils.py        # Speech recognition & transcript cleaning
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker container setup
├── start.sh               # Container startup script
└── README.md              # Project documentation
```

---

## 🧩 Qualification Logic

### Renovation Questions

1. Do you own your home?
2. Is your budget over ten thousand dollars?
3. Are you planning to start within three months?

### Loan Questions

1. Are you a salaried employee?
2. Is your monthly salary above twenty five thousand rupees?
3. Do you live in a metro city?

---

### Evaluation Rules

| Condition | Renovation Bot | Loan Bot |
|-----------|-------------|-----------|
| All answers YES | Hot Lead | Eligible |
| Any answer NO | Not Qualified | Not Eligible |

---

## 🗣 Transcript Handling

The chatbot normalizes speech input to correctly interpret user intent.

### Supported YES Variations

```
yes, yeah, yup, yup, ok, okay, sure, correct, right, haan, ha, ji, yes please
```

### Supported NO Variations

```
no, nope, nah, not, never, nahi, na
```

### Multilingual & Noise Filtering

- Removes special characters
- Removes non-English characters
- Converts speech variations into boolean answers

---

## 🛠 Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/siddique0786/Voice-Based-Qualification-Chatbot.git
cd YOUR_REPO_NAME
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate      # Linux / Mac
venv\Scripts\activate         # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running Application

### Run FastAPI Server

```bash
uvicorn main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

## 🐳 Running Using Docker

### Build Docker Image

```bash
docker build -t voice-chatbot .
```

### Run Container

```bash
docker run -p 8000:8000 voice-chatbot
```

---

## 🔄 API Flow

### Step 1 — Select Bot Type
User selects:
- Renovation Bot
- Loan Bot

---

### Step 2 — Voice Interaction
System asks 3 questions sequentially.

---

### Step 3 — Transcript Processing
Speech input is cleaned and converted to YES/NO.

---

### Step 4 — Evaluation
System evaluates answers and returns result.

---

## 📦 Example Response

```json
{
  "status": "Hot Lead",
  "message": "You qualify as a priority customer."
}
```

---

## 🧪 Testing

You can test APIs using:

- Postman
- Swagger UI → `http://127.0.0.1:8000/docs`

---

## ⚙️ Technologies Used

- Python
- FastAPI
- SpeechRecognition
- Docker
- Text-to-Speech
- REST APIs

---

## 📈 Future Improvements

- Multi-language voice support
- Database lead storage
- Admin dashboard
- Advanced NLP intent detection
- Call center CRM integration

---

## 👨‍💻 Author

Md Chand Hussain Siddique  
AI / ML & GenAI Developer  

---

## 📄 License

This project is for assessment and demonstration purposes.

---

⭐ If you found this helpful, consider giving it a star!
