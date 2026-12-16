"""
Speech to Text - listens to your microphone and writes what you say.

Setup (one time):
    pip install SpeechRecognition pyaudio

    If pyaudio fails to install:
      - Windows:  pip install pipwin && pipwin install pyaudio
      - macOS:    brew install portaudio && pip install pyaudio
      - Linux:    sudo apt install python3-pyaudio portaudio19-dev

Run:
    python speech_to_text.py

Speak into your microphone. Each sentence appears on screen and is
saved to transcript.txt. Say "stop listening" or press Ctrl+C to quit.
"""

import datetime
import speech_recognition as sr

OUTPUT_FILE = "transcript.txt"
LANGUAGE = "en-AU"   # change to "en-US", "en-GB", "hi-IN", "ar-SA", etc.
STOP_PHRASE = "stop listening"


def main():
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 1.0  # seconds of silence that end a sentence

    try:
        mic = sr.Microphone()
    except OSError:
        print("No microphone found. Plug one in and try again.")
        return

    with mic as source:
        print("Adjusting for background noise... please stay quiet for a second.")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        print(f"\nListening! Speak now. Say '{STOP_PHRASE}' or press Ctrl+C to quit.")
        print(f"Your words are being saved to {OUTPUT_FILE}\n")

        with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
            f.write(f"\n--- Session started {datetime.datetime.now():%Y-%m-%d %H:%M} ---\n")

            while True:
                try:
                    audio = recognizer.listen(source, phrase_time_limit=30)
                    text = recognizer.recognize_google(audio, language=LANGUAGE)
                except sr.UnknownValueError:
                    continue  # couldn't understand - just keep listening
                except sr.RequestError as e:
                    print(f"Speech service error (check your internet): {e}")
                    continue
                except KeyboardInterrupt:
                    break

                if text.strip().lower() == STOP_PHRASE:
                    break

                print(f"> {text}")
                f.write(text + "\n")
                f.flush()

    print(f"\nDone. Your text is saved in {OUTPUT_FILE}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\nDone. Your text is saved in {OUTPUT_FILE}")
