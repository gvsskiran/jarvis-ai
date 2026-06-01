# jarvis.py

import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os

memory_file = "memory.txt"

engine = pyttsx3.init()


def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except:
        return ""


def save_memory(key, value):
    with open(memory_file, "a") as file:
        file.write(f"{key}:{value}\n")


def load_memory():
    data = {}
    if os.path.exists(memory_file):
        with open(memory_file, "r") as file:
            for line in file:
                if ":" in line:
                    key, value = line.strip().split(":", 1)
                    data[key] = value
    return data


def jarvis():

    memory = load_memory()

    speak("Hello, I am Jarvis. How can I help you?")

    if "name" in memory:
        speak(f"Welcome back {memory['name']}")

    while True:

        command = listen()

        if command == "":
            continue

        elif "exit" in command:
            speak("Goodbye")
            break

        elif "my name is" in command:
            name = command.replace("my name is", "").strip()
            memory["name"] = name
            save_memory("name", name)
            speak(f"Nice to meet you {name}")

        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"Current time is {time}")

        elif "youtube" in command:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif "google" in command:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        elif "trailer" in command:
            speak("Opening trailer")
            query = command.replace("trailer", "").strip()
            url = f"https://www.youtube.com/results?search_query={query}+trailer"
            webbrowser.open(url)

        elif "hello" in command or "hi" in command:
            speak("Hello!")

        elif command in memory:
            speak(memory[command])

        else:
            speak("I don't know this. Tell me the answer")
            answer = input("Type answer: ")
            save_memory(command, answer)
            memory[command] = answer
            speak("Learned something new")


jarvis()