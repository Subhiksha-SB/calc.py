import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import random
import subprocess


# -------------------- Voice Engine Setup --------------------

def setup_engine():
    try:
        engine = pyttsx3.init('sapi5')  # Best for Windows
    except:
        engine = pyttsx3.init()

    voices = engine.getProperty('voices')

    if voices:
        engine.setProperty('voice', voices[0].id)

    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)

    return engine


engine = setup_engine()


def speak(audio):
    print(f"Starky: {audio}")
    engine.say(audio)
    engine.runAndWait()


# -------------------- Greeting --------------------

def wish_me():
    hour = int(datetime.datetime.now().hour)

    if 0 <= hour < 12:
        speak("Good Morning Sir!")
    elif 12 <= hour < 18:
        speak("Good Afternoon Sir!")
    else:
        speak("Good Evening Sir!")

    speak("I am Starky. Please tell me how may I help you.")


# -------------------- Listening Function --------------------

def take_command():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.pause_threshold = 1
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)

        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"You said: {query}\n")
        return query.lower()

    except sr.WaitTimeoutError:
        speak("I did not hear anything.")
        return "none"

    except sr.UnknownValueError:
        speak("Sorry, I could not understand. Please say that again.")
        return "none"

    except sr.RequestError:
        speak("Internet connection problem. Please check your connection.")
        return "none"

    except Exception as e:
        print("Error:", e)
        speak("There is a microphone error. Please check your microphone.")
        return "none"


# -------------------- Main Assistant Logic --------------------

def run_assistant():
    wish_me()

    while True:
        query = take_command()

        if query == "none":
            continue

        # Exit commands
        if "exit" in query or "stop" in query or "bye" in query or "quit" in query:
            speak("Thank you Sir. Have a nice day.")
            break

        # Wikipedia search
        elif "wikipedia" in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "").strip()

            if query == "":
                speak("Please tell me what I should search on Wikipedia.")
                continue

            try:
                result = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                speak(result)
            except wikipedia.exceptions.DisambiguationError:
                speak("There are multiple results. Please be more specific.")
            except wikipedia.exceptions.PageError:
                speak("Sorry, I could not find any Wikipedia page for that.")
            except Exception:
                speak("Sorry, I could not search Wikipedia right now.")

        # Open websites
        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "open gmail" in query:
            speak("Opening Gmail")
            webbrowser.open("https://mail.google.com")

        elif "open github" in query:
            speak("Opening GitHub")
            webbrowser.open("https://github.com")

        elif "open stack overflow" in query:
            speak("Opening Stack Overflow")
            webbrowser.open("https://stackoverflow.com")

        # Google search
        elif "search" in query:
            search_query = query.replace("search", "").replace("google", "").strip()

            if search_query == "":
                speak("What should I search?")
            else:
                speak(f"Searching Google for {search_query}")
                webbrowser.open(f"https://www.google.com/search?q={search_query}")

        # Time
        elif "time" in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {current_time}")

        # Date
        elif "date" in query:
            current_date = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {current_date}")

        # Open apps
        elif "open notepad" in query:
            speak("Opening Notepad")
            subprocess.Popen("notepad.exe")

        elif "open calculator" in query:
            speak("Opening Calculator")
            subprocess.Popen("calc.exe")

        elif "open command prompt" in query:
            speak("Opening Command Prompt")
            subprocess.Popen("cmd.exe")

        elif "open vs code" in query or "open visual studio code" in query:
            speak("Opening Visual Studio Code")
            try:
                subprocess.Popen("code")
            except:
                speak("VS Code is not added to system path.")

        # Play music
        elif "play music" in query:
            music_dir = "C:\\Users\\Public\\Music"

            try:
                songs = os.listdir(music_dir)

                if len(songs) > 0:
                    speak("Playing music")
                    song = random.choice(songs)
                    os.startfile(os.path.join(music_dir, song))
                else:
                    speak("No music files found in the music folder.")

            except:
                speak("Music folder not found. Please change the music directory in the code.")

        # Joke
        elif "joke" in query:
            jokes = [
                "Why did the computer go to the doctor? Because it had a virus.",
                "Why do programmers prefer dark mode? Because light attracts bugs.",
                "Why was the math book sad? Because it had too many problems.",
                "What do you call a computer that sings? A Dell."
            ]
            speak(random.choice(jokes))

        # Who are you
        elif "who are you" in query:
            speak("I am Starky, your personal desktop voice assistant.")

        # Help
        elif "help" in query or "what can you do" in query:
            speak("I can open websites, search Google, search Wikipedia, tell time, tell date, open apps, play music, and tell jokes.")

        # Default response
        else:
            speak("Sorry, I do not know that command yet.")


# -------------------- Program Starts Here --------------------

if __name__ == "__main__":
    run_assistant()