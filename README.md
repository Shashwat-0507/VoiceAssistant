# Voice Assistant – Syntecxhub Internship Task 4

This is my voice assistant project made for the Syntecxhub AI internship (Task 4, Project 1).

It uses your microphone to take voice commands and responds back using text to speech.

## what it can do

- tell the current time
- tell todays date
- search google for anything
- open youtube or search on youtube
- tell a random joke
- say help to get the full list

## how to run it

first install the libraries:
```bash
pip install -r requirements.txt
```

then just run:
```bash
python assistant.py
```

make sure your mic is connected and you have internet (needed for speech recognition)

## libraries used

- SpeechRecognition – converts voice to text using google
- pyttsx3 – text to speech, works offline
- PyAudio – for accessing the microphone

## note

if PyAudio gives an error while installing on Windows, download the .whl file manually from here:
https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

and install it with:
```bash
pip install PyAudio‑0.2.11‑cp311‑cp311‑win_amd64.whl
```