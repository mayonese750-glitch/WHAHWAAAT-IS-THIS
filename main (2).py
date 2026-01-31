import speech_recognition as sr
import pyttsx3
from datetime import datetime

# --- инициализация ---
recognizer = sr.Recognizer()
engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

def speak(text):
    print("Ассистент:", text)
    engine.say(text)
    engine.runAndWait()



def listen():
    with sr.Microphone() as source:
        print("Слушаю...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio, language="ru-RU")
        print("Вы сказали:", command)
        return command.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Ошибка сервиса распознавания")
        return ""

def show_help():
    commands = [
        "Привет — поздороваться",
        "Который час или Время — узнать текущее время",
        "Помощь или Help — список всех команд",
        "Выход или Пока — завершить работу"
    ]

    speak("Вот что я умею:")
    for cmd in commands:
        speak(cmd)



# --- основной цикл ---
speak("Привет! Я голосовой ассистент. Скажи «помощь», чтобы узнать все мои команды.")

while True:
    command = listen()

    if command == "":
        continue

    if "привет" in command:
        speak("Привет! Рад тебя слышать")

    elif "время" in command or "который час" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"Сейчас {now}")

    elif "помощь" in command or "help" in command or "что ты умеешь" in command:
        show_help()

    elif "выход" in command or "пока" in command:
        speak("До свидания!")
        break

    else:
        speak("Я пока не знаю такую команду. Скажи «помощь»")

