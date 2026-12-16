# 🎤 Speech to Text

A simple Python project that listens to your voice and writes what you say as text.

It comes in two versions:

| File | Where it runs |
|------|---------------|
| `speech_to_text.py` | On your own computer (uses your microphone directly) |
| `speech_to_text_colab.ipynb` | In Google Colab (records through your browser) |

Everything you say is saved to `transcript.txt`.

## Run on your computer

1. Install Python 3.8 or newer.
2. Install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
   If `pyaudio` fails to install:
   - **Windows:** `pip install pipwin && pipwin install pyaudio`
   - **macOS:** `brew install portaudio && pip install pyaudio`
   - **Linux:** `sudo apt install python3-pyaudio portaudio19-dev`
3. Run it:
   ```bash
   python speech_to_text.py
   ```
4. Start speaking. Say **"stop listening"** or press **Ctrl+C** to quit.

## Run in Google Colab

1. Open `speech_to_text_colab.ipynb` in [Google Colab](https://colab.research.google.com/).
2. Run the cells from top to bottom.
3. When your browser asks to use the microphone, click **Allow**.
4. Each recording lasts 10 seconds. Press Enter to record again, or type `q` to quit.

## Change the language

Edit the `LANGUAGE` setting near the top of either file, for example:
`"en-US"`, `"en-GB"`, `"en-AU"`, `"hi-IN"`, `"ar-SA"`, `"es-ES"`.

## How it works

Audio is captured from the microphone and sent to Google's free Web Speech API
through the [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) library,
which returns the text. An internet connection is required.

## License

MIT
