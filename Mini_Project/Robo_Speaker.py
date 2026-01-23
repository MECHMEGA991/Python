import win32com.client


speaker =win32com.client.Dispatch("SAPI.SpVoice")

while True:
    text=input("Enter What u want (type exit) : ")

    if(text.lower()=="exit"):
        speaker.Speak("Bye bye")
        break

    speaker.Speak(text)