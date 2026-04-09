import pyttsx3 #text-speech conversion
import speech_recognition as sr  #speech recognition voice[0],voice[1]
import datetime #actual date and time
import wikipedia #to read,speak the senetences from wikipedia
import webbrowser #to open any websites
import musiclib
import os #for apps
import psutil

def speak(audio):
    engine = pyttsx3.init('sapi5')  # init fresh each time
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # voice[1]=female-voice, voice[0]=male 
    engine.say(audio)
    engine.runAndWait()

#battery fnx 
def get_battery():
    battery=psutil.sensors_battery()
    percentage=battery.percent
    plugged=battery.power_plugged
    if plugged:
        return(f"Battery is at{percentage} percent and charging")
    else:
        return(f"Battery is at{percentage} percent")

#Greeting
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good morning !")
    elif hour >= 12 and hour < 18:
        speak("Good afternoon") 
    else:
        speak("Good evening!")

    speak("I am Nova  , how may I help you!")

def takeCommand(): #it takes all the commands in audio form and returns them in  string format
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold=1
        r.energy_threshold=300 #it helps to reduce unnecessary voices(background voices)
        audio=r.listen(source)

    #try block  is written when there are chances of error:
    try:
        print("Recognizing...")
        query=r.recognize_google(audio,language='en-in')
        print(f"You said:{query}\n")

        if(query.lower()=="nova"): #this program gets activiated from the start of the program itself , this jarvis word is  for checking the working state of the system is fine
            speak("Yes Chief")
        
    except Exception as e:  # if it fails to listen user command than it will return the below string with NONE
        print("Say That Again Please...")
        return ""
    return query
if __name__ == "__main__":
    wishMe()
    while True:
        query=takeCommand().lower()
       
        #wikipedia
        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query=query.replace("wikipedia","")
            results=wikipedia.summary(query,sentences=2) #it will read upto 2 sentences
            speak("According to Wikipedia")
            print(results)  #it will print the string 2 sentences from the wikipedia
            speak(results)  # it will speak 
        
        #websites
        elif 'open youtube' in query:
            webbrowser.open("https://www.youtube.com/")
        
        elif 'open google' in query:
            webbrowser.open("https://www.google.com/")
        
        
        elif 'open linkedin' in query:
            webbrowser.open("https://www.linkedin.com/feed/")
        
        elif 'open lens' in query:
            webbrowser.open("https://geolens.in/")
        
        elif 'open whatsapp' in query:   #'currentaffaris' capital letters cannot be used
            webbrowser.open("https://web.whatsapp.com/")
        
        elif 'open instagram' in query:
            webbrowser.open("https://www.instagram.com/")
        
        elif 'open spotify' in query:
            webbrowser.open("https://www.spotify.com/")
        
        
        #making nova ALIVE:
        elif 'good one' in query:
            speak("Thank you Chief!, I'm always here to help")
        
        elif 'how is your day' in query:
            speak("I’m doing great! Thanks for asking. How about you?")
        
        elif 'doing good' in query or 'i am good' in query:
            speak("Great! Anything you need, I am here to help")


        #apps
        elif 'open notepad' in query:
            os.startfile("notepad.exe")
        
        elif 'open calculator' in query:
            os.startfile("calc.exe")
        
        elif 'open chrome' in query:
            os.startfile("chrome.exe")

        #setting:
        #it uses os.system("start ms-settings:") ,it is necessary to put (:) as it is in URL of the system
        elif 'open settings' in query:
            os.system("start ms-settings:")

        #introduction
        elif 'introduce yourself' in query:
            speak("Hello! I am Nova, your personal virtual assistant, designed to help you with information, tasks, and entertainment. I was created by my chief Shree, who programmed me to listen, understand, and respond to your commands in real time. Whether you need to search the web, play music, check the time, or explore something new, I am always ready to assist you. Together, let's make your day smarter and easier.")



        #music:
        #query=command that user gives, if play music exits in query than replace play music with the user commmand ie ""(empty string) and if that song play night exits in  the file musiclib than play the song 
        elif 'play music' in query:
            song = query.replace("play music", "").strip()
            if song in musiclib.music:
                webbrowser.open(musiclib.music[song])
        
        #Real-time Features:
        elif 'time' in query:
            strtime=datetime.datetime.now().strftime("%H,%M,%S")
            speak(f"Chief the time is{strtime}")
        
        elif 'weather' in query:
            webbrowser.open("https://www.weather.com/") 
            
        elif 'news' in query:
            webbrowser.open("https://news.google.com/home?hl=en-IN&gl=IN&ceid=IN:en")
        
        elif 'battery' in query:
            response=get_battery()
            speak(response)
        
        #search and automation
        elif 'search for' in query:
            search_term=query.replace("search for","").lower()
            webbrowser.open(f"https://www.google.com/search?q={search_term}")
        
        #System Based Commands:
        #putting the system for a sleep:
        elif 'sleep system' in query:
            speak("do you really want to put the system for a sleep?")
            confirm=input("Enter 'y' for sleep else 'n' for cancellation:").lower()

            if(confirm=='y'):
                speak("okay the system is going for a sleep")
                os.system("powershell -command Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.Application]::SetSuspendState('Suspend', $false, $false)")
            else:
                speak("Command for sleep is cancelled...")
        
            
