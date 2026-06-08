import pyttsx3
import speech_recognition as sr
import datetime

# Initialize the speaking engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id) # 0 is male voice (Jarvis), 1 is female

def speak(text):
    """This function makes Jarvis speak out loud"""
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def wish_me():
    """Jarvis greets you based on the time of day"""
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning Bhuvanesh!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon Bhuvanesh!")
    else:
        speak("Good Evening Bhuvanesh!")
    speak("I am Jarvis. How can I assist you today?")

def take_command():
    """This function listens to your microphone and converts it to text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎙️ Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("🤖 Recognizing voice pattern...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You said: {query}\n")
    except Exception as e:
        print("Jarvis: fields unclear. Could you please say that again?")
        return "None"
    return query

# --- MAIN EXECUTION LOOP ---
if __name__ == "__main__":
    wish_me()
    while True:
        query = take_command().lower()

        # Simple command executions
        if 'hello' in query:
            speak("Hello boss, ready for instructions.")
            
        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The current time is {strTime}")
            
        elif 'offline' in query or 'quit' in query:
            speak("Shutting down core systems. Goodbye Bhuvanesh.")
            break