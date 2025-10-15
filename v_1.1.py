import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import speech_recognition as sr
import pyttsx3

# Load environment variables
load_dotenv()

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.getenv("SPOTIPY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIPY_CLIENT_SECRET"),
    redirect_uri=os.getenv("SPOTIPY_REDIRECT_URI"),
    scope="user-modify-playback-state user-read-playback-state user-read-currently-playing"
))

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio)
        print("You said:", query)
        return query.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return ""

while True:
    command = listen()

    if "goldstein" in command:
        speak("What would you like to listen to")
        song = listen()

        if song:
            results = sp.search(q=song, type="track", limit=1)
            track_uri = results['tracks']['items'][0]['uri']
            sp.start_playback(uris=[track_uri])
            print("Playing:", results['tracks']['items'][0]['name'], "by", results['tracks']['items'][0]['artists'][0]['name'])

    elif "drop my needle" in command.lower():
        speak("Indeed")
        results = sp.search(q="Jingle Bells (Bombay Dub Orchestra Remix)", type="track", limit=1)
        track_uri = results['tracks']['items'][0]['uri']
        sp.start_playback(uris=[track_uri])
        name = results['tracks']['items'][0]['name']
        artist = results['tracks']['items'][0]['artists'][0]['name']
        print(f"Playing: {name} by {artist}")
