#pip install pyaudio
#pip install speechrecognition
import speech_recognition as sr
def speech_txt():
    r=sr.Recognizer()
    while True:
        with sr.Microphone() as source:  #source=sr.Microphone()
            print("speak Now......")
            audio=r.listen(source)

        try:
            text=r.recognize_google(audio)
            print("you said",text)
            if text=='stop':
                break
        except:
            print("Didnt hear anythinng")
speech_txt()