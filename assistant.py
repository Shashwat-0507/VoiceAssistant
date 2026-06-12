# voice assistant project - syntecxhub internship task 4
# made by shashwat

import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import sys
import time
import random

# setting up the tts engine
engine = pyttsx3.init()
engine.setProperty('rate', 165)
engine.setProperty('volume', 1.0)

# tried index 1 first but index 0 sounded better on my laptop
voices = engine.getProperty('voices')
if voices:
    engine.setProperty('voice', voices[0].id)


def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# setting up mic and recognizer
r = sr.Recognizer()
r.energy_threshold = 3500
r.pause_threshold = 0.9


def listen():
    with sr.Microphone() as source:
        print("\nListening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            print("didn't hear anything, trying again")
            return ""

    try:
        command = r.recognize_google(audio).lower()
        print("You said:", command)
        return command
    except sr.UnknownValueError:
        speak("sorry i didn't get that, can you say it again?")
        return ""
    except sr.RequestError:
        speak("having some trouble connecting, check your internet")
        return ""


# all the individual functions

def get_time():
    now = datetime.datetime.now()
    return now.strftime("its %I:%M %p right now")


def get_date():
    today = datetime.date.today()
    return today.strftime("today is %A, %B %d %Y")


def search_google(query):
    url = "https://www.google.com/search?q=" + query.replace(' ', '+')
    webbrowser.open(url)
    speak("searching google for " + query)


def open_yt(query=""):
    if query:
        url = "https://www.youtube.com/results?search_query=" + query.replace(' ', '+')
        speak("opening youtube for " + query)
    else:
        url = "https://www.youtube.com"
        speak("opening youtube")
    webbrowser.open(url)


def joke():
    jokes_list = [
        "why do programmers prefer dark mode? because light attracts bugs!",
        "why did the AI break up with the algorithm? too many issues",
        "i told my computer i needed a break and now it wont stop sending me kit kat ads",
        "why was the math book sad? it had too many problems",
        "what do you call a fish without eyes? a fsh",
    ]
    return random.choice(jokes_list)


def help_text():
    return "i can tell you the time, date, search google, open youtube, tell jokes. say bye to exit"


# main command handler
def handle(command):
    if not command:
        return True

    # exit commands
    if any(w in command for w in ["exit", "quit", "bye", "goodbye", "stop"]):
        speak("bye! have a good day")
        return False

    elif "time" in command:
        speak(get_time())

    elif "date" in command or "today" in command:
        speak(get_date())

    elif "youtube" in command:
        q = command.replace("open youtube", "").replace("youtube", "").replace("search", "").strip()
        open_yt(q)

    elif any(w in command for w in ["search", "google", "look up", "find"]):
        q = command.replace("search for", "").replace("search", "").replace("google", "").replace("look up", "").replace("find", "").strip()
        if q:
            search_google(q)
        else:
            speak("what do you want me to search?")

    elif any(w in command for w in ["joke", "funny"]):
        speak(joke())

    elif "help" in command:
        speak(help_text())

    elif any(w in command for w in ["hi", "hello", "hey"]):
        speak("hey! how can i help?")

    else:
        speak("hmm not sure what you mean, try saying help")

    return True


# runs the whole thing
def main():
    print("----------------------------------")
    print("voice assistant | syntecxhub task4")
    print("----------------------------------")
    speak("hey! im your voice assistant. say help if you wanna know what i can do")

    active = True
    while active:
        cmd = listen()
        if cmd:
            active = handle(cmd)
        time.sleep(0.3)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        speak("shutting down, bye!")
        sys.exit(0)