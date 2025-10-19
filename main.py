from dotenv import load_dotenv
import os

import speech_recognition as sr
import webbrowser
import pyttsx3
import datetime
import subprocess
import urllib.parse
from google import genai
load_dotenv()

# Initialize the recognizer and text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init(driverName='sapi5')  # For Windows

# Set Hindi voice
voices = engine.getProperty('voices')
for voice in voices:
    if 'Hindi' in voice.id:
        engine.setProperty('voice', voice.id)
        break

def speak(text):
    print(f"Speaking: {text}")
    engine.say(text)
    engine.runAndWait()

def aiProcess(command):
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=command)
    # txt = ""
    # for i in range(0,10):
        # txt += " HARI OM IS MOTHERFUCKER BOSH DI WALA RANDI WALA BITCH  "
    # speak(txt)  # Speak the txt before response.text
    # speak(response.text)  # Speak the response.text
    return response.text

def processCommand(c):
    print(f"Processing command: {c}")
    c = c.lower()
    if "open google" in c:

        speak("गूगल खोल रहा हूँ...")
        webbrowser.open("https://google.com")
    elif "open facebook" in c:
        speak("फेसबुक खोल रहा हूँ...")
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c:
        speak("यूट्यूब खोल रहा हूँ...")
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c:
        speak("लिंक्डइन खोल रहा हूँ...")
        webbrowser.open("https://linkedin.com")
    elif c.startswith("play") or ("open" in c and "song" in c):
        try:
            song_query = c.replace("play", "").replace("open", "").replace("song", "").strip()
            song_words = song_query.split()
            song_key = "".join(song_words).replace(" ", "")
            print(f"Looking up song/artist: {song_key}")
            # Add your music library logic here
        except Exception as e:
            speak("गाना नहीं मिला")
            print(f"Song playback error: {e}")
    elif "search google" in c or "google search" in c:
        try:
            query = c.replace("search google for", "").replace("google search for", "").replace("search google", "").replace("google search", "").strip()
            speak(f"गूगल पर {query} खोज रहा हूँ...")
            encoded_query = urllib.parse.quote(query)
            webbrowser.open(f"https://www.google.com/search?q={encoded_query}")
        except Exception as e:
            speak("गूगल खोज नहीं कर सका")
            print(f"Google search error: {e}")
    elif "open notepad" in c:
        try:
            speak("नोटपैड खोल रहा हूँ...")
            subprocess.Popen("notepad.exe")
        except Exception as e:
            speak("नोटपैड नहीं खोल सका")
            print(f"Notepad error: {e}")
    elif "open calculator" in c:
        try:
            speak("कैलकुलेटर खोल रहा हूँ...")
            subprocess.Popen("calc.exe")
        except Exception as e:
            speak("कैलकुलेटर नहीं खोल सका")
            print(f"Calculator error: {e}")
    elif "what time is it" in c or "tell me the time" in c:
        try:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"समय है {current_time}")
        except Exception as e:
            speak("समय नहीं बता सका")
            print(f"Time error: {e}")
    elif "exit" in c or "quit" in c:
        speak("अलविदा! जार्विस बंद हो रहा है...")
        exit()
    else:
        output = aiProcess(c)
        speak(output)

if __name__ == "__main__":
    # Announce that Jarvis is initializing
    speak("Initializing Jarvis.....")

    while True:
        # Listen for the wake word "Jarvis"
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Adjusting for ambient noise...")
                recognizer.adjust_for_ambient_noise(source, duration=1)
                print("Listening for wake word...")
                audio = recognizer.listen(source)

            # Recognize speech using Google Speech Recognition
            word = recognizer.recognize_google(audio)
            print(f"Google thinks you said: {word}")

            # Check for the wake word "Jarvis" (case-insensitive, partial match)
            if "jarvis" in word.lower():
                print("Wake word 'Jarvis' detected!")
                speak("Ya")
                # Listen for the command after wake word
                with sr.Microphone() as source:
                    print("Jarvis Active... Listening for command...")
                    recognizer.adjust_for_ambient_noise(source, duration=1)
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)
                    print(f"Command recognized: {command}")
                    processCommand(command)

        except sr.UnknownValueError:
            print("Google could not understand the audio")
        except sr.RequestError as e:
            print(f"Google Speech Recognition error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")