import pyttsx3
import speech_recognition as sr

# Initialize engine
engine = pyttsx3.init()

engine.setProperty('rate', 150)

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)


def speak(text):

    try:

        engine.say(text)

        engine.runAndWait()

    except Exception as e:

        print("Speech Error:", e)


def listen():

    recognizer = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=10
            )

        text = recognizer.recognize_google(audio)

        return text

    except sr.WaitTimeoutError:

        return None

    except sr.UnknownValueError:

        return None

    except sr.RequestError:

        return "Speech service unavailable."

    except Exception as e:

        return f"Voice Error: {str(e)}"