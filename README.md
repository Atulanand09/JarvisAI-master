🤖 Jarvis – AI Voice Assistant using Python & Gemini API

Jarvis is a Python-based AI Voice Assistant that listens for a wake word (“Jarvis”), understands voice commands, performs system and web actions, and responds intelligently using Google Gemini AI.
It supports Hindi voice output, making it user-friendly and interactive.

🚀 Features

🎙️ Wake word detection: “Jarvis”

🧠 AI-powered responses using Google Gemini API

🗣️ Text-to-Speech (Hindi voice support)

🌐 Open websites:

Google

YouTube

Facebook

LinkedIn

🔍 Google Search via voice

🧮 Open system apps:

Notepad

Calculator

⏰ Tell current time

❌ Exit command

🧩 Fallback to AI for unknown commands

🛠️ Technologies Used

Python

SpeechRecognition

pyttsx3

Google Gemini API

dotenv

Webbrowser & Subprocess

📂 Project Structure
Jarvis/
│
├── main.py              # Main Jarvis program
├── .env                 # Environment variables (API Key)
├── requirements.txt     # Required Python libraries
└── README.md            # Project documentation

🔑 Environment Setup

Create a .env file in the project root:

GOOGLE_API_KEY=your_google_gemini_api_key


Install required dependencies:

pip install -r requirements.txt

▶️ How to Run
python main.py


🗣️ Say “Jarvis”, wait for the response, then give your command.

🎯 Example Voice Commands

“Jarvis open Google”

“Jarvis search google for Python programming”

“Jarvis open calculator”

“Jarvis what time is it”

“Jarvis who is APJ Abdul Kalam”

🌍 Language Support

Voice output in Hindi

Voice recognition in English

Easily extendable to other languages

⚠️ Platform Notes

Optimized for Windows (uses sapi5 TTS engine)

Microphone access required

Internet connection required for speech recognition & AI responses

📌 Future Improvements

🎶 Music playback integration

🖥️ Cross-platform (Linux & macOS) support

📱 GUI interface

🧠 Memory & personalization

🏠 Smart home integration

👨‍💻 Author

ATUL ANAND
🎓 Computer & Information Technology Student
💡 Passionate about AI, Python & Automation
