# Voice Assistant

A voice agent built with LiveKit Agents and Google Gemini. It is set up to hold a voice conversation and to read or set room temperatures through function tools. The temperatures are sample data, not real devices.

## Stack

- LiveKit Agents 1.9
- Gemini: speech-to-text, LLM and text-to-speech
- Silero voice activity detection

## Project structure

- `main.py`: starts the agent session
- `api.py`: agent instructions and temperature tools
- `requirements.txt`: dependencies

## Setup (Windows)

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the project folder:

```dotenv
LIVEKIT_URL=""
LIVEKIT_API_KEY=""
LIVEKIT_API_SECRET=""
GOOGLE_API_KEY=""
GOOGLE_GENAI_API_VERSION="v1beta"
```

## Run

```bash
python main.py dev
```

Then open the Agent Console in LiveKit Cloud and start a session.

## Try it

- "What's the temperature in the kitchen?"
- "Set the bedroom to 18"

## Status

Work in progress. Spoken replies are still being debugged.