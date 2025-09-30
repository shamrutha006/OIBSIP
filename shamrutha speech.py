import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize the recognizer and text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Capture voice command and convert to text"""
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio)
            command = command.lower()
            print(f"You said: {command}")
            return command
    except:
        return ""

def run_assistant():
    speak("Hello! I am your Python voice assistant. How can I help you?")
    
    while True:
        command = listen()

        if "hello" in command:
            speak("Hi there! How are you?")
        
        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time}")
        
        elif "date" in command:
            date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today is {date}")
        
        elif "search" in command:
            speak("What do you want me to search?")
            query = listen()
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
            speak(f"Here are the results for {query}")
        
        elif "exit" in command or "bye" in command:
            speak("Goodbye! Have a great day.")
            break

# Run the assistant
run_assistant()import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize the recognizer and text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Capture voice command and convert to text"""
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio)
            command = command.lower()
            print(f"You said: {command}")
            return command
    except:
        return ""

def run_assistant():
    speak("Hello! I am your Python voice assistant. How can I help you?")
    
    while True:
        command = listen()

        if "hello" in command:
            speak("Hi there! How are you?")
        
        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time}")
        
        elif "date" in command:
            date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today is {date}")
        
        elif "search" in command:
            speak("What do you want me to search?")
            query = listen()
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
            speak(f"Here are the results for {query}")
        
        elif "exit" in command or "bye" in command:
            speak("Goodbye! Have a great day.")
            break


run_assistant()