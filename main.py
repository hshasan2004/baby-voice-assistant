import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musicLibrary
import requests
import random
import os
from dotenv import load_dotenv
  
load_dotenv()
news_api_key = os.getenv("NEWS_API_KEY")
news_url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={news_api_key}"

# Initialize speech recognizer
r = sr.Recognizer()


def speak(text):
    """Convert text to speech"""
    print("Speaking:", text)

    engine = pyttsx3.init("sapi5")
    engine.setProperty("rate", 170)
    engine.setProperty("volume", 1.0)

    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[1].id)

    engine.say(text)
    engine.runAndWait()


def processCommand(command):
    """Process user commands"""
    command = command.lower()

    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif command.startswith("play"):
        parts = command.split(" ")

        if len(parts) >= 2:
            song = parts[1]

            if song in musicLibrary.music:
                speak(f"Playing {song} music")
                link = random.choice(musicLibrary.music[song])
                webbrowser.open(link)
            else:
                speak("Music not found")

    elif "news" in command:
        speak("Fetching latest news...")
        response = requests.get(news_url)
        data = response.json()

        if data["status"] == "ok":
            articles = data["articles"][:1] 
            for article in articles:
                speak(article["title"])
        else:
            speak("Sorry, I couldn't fetch the news at the moment.")

    else:
        speak("Sorry, I did not understand the command")


if __name__ == "__main__":
    speak("Initializing Baby")

    while True:
        try:
            # Listen for wake word
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=0.5)
                print("Say baby...")
                audio = r.listen(
                    source,
                    phrase_time_limit=1
                )

            word = r.recognize_google(audio)
            print("Heard:", word)

            # Wake word detection
            if "baby" in word.lower():
                speak("Yes")
                # time.sleep(0.1)

                # Listen for command
                with sr.Microphone() as source:
                    print("Listening...")
                    audio = r.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=3
                    )

                command = r.recognize_google(audio)
                print("Command:", command)

                # Execute command
                processCommand(command)

        except sr.UnknownValueError:
            print("Could not understand audio")

        except sr.WaitTimeoutError:
            print("Listening timed out")

        except Exception as e:
            print("Error:", e)