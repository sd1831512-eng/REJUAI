
# RIJU AI — Android + Python backend starter

This is a starter project, not a prebuilt APK. It includes:
- Android app source (Kotlin + Jetpack Compose)
- Python FastAPI backend
- Bengali/English AI chat through OpenAI Responses API
- Built-in JSON knowledge base
- Optional web search tool through the model
- Android speech recognition and text-to-speech
- A simple custom RIJU AI SVG logo

## 1. Requirements
- Android Studio (current stable) with Android SDK
- Python 3.10+
- An OpenAI API key for AI answers
- Internet connection

## 2. Start the backend
Open a terminal in `backend/`:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Set your API key as an environment variable (never put it in the Android app):

```bash
# Windows PowerShell
$env:OPENAI_API_KEY="YOUR_KEY"
# macOS/Linux
export OPENAI_API_KEY="YOUR_KEY"
```

Run:
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

For a real phone, replace `10.0.2.2` in Android `MainActivity.kt` with your computer's LAN IP,
and ensure both devices are on the same Wi-Fi. For production, deploy the backend over HTTPS.
Do not expose the development server directly to the public internet.

## 3. Build Android APK
1. Open the `android/` folder in Android Studio.
2. Let Gradle sync.
3. Select Build > Build Bundle(s) / APK(s) > Build APK(s).
4. Android Studio will show the generated APK location.

The included app requests microphone permission only when voice input is used.
Android's built-in speech recognition may send audio to the device's speech service.

## 4. Web search
The backend exposes the model's web-search capability using the Responses API `web_search` tool.
Availability depends on API account/model access and current API support. If unavailable, the backend
returns a readable error; normal chat and local knowledge still work.

## 5. Customize your knowledge
Edit `backend/data.json`. Add question-answer pairs under `knowledge`.
The backend sends this small knowledge base as context; it is not model training.

## Security
- Keep `OPENAI_API_KEY` only on the backend.
- Add authentication, rate limits, abuse controls, and HTTPS before public deployment.
- Never commit `.env` or API keys.
