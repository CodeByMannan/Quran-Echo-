import speech_recognition as sr
import data_search
import json 

with open("quran.json" , "r") as f:
    quran = json.load(f)


def main():

    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        r.pause_threshold = 1

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=20)
            text = r.recognize_google(audio, language="ar-SA")
            return  text
        except sr.WaitTimeoutError:
            return "خطأ: لم يتم الكشف عن أي كلام."
        except sr.UnknownValueError:
            return "خطأ: تعذر فهم الصوت."
        except sr.RequestError as e:
            return  f"API error:  {e}"
           
if __name__ == "__main__":
    main()
