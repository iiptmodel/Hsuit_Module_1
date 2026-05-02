# Project Documentation: Medical Voice Assistant

## Overview
This project is a local, voice-enabled AI healthcare assistant. It allows users to record audio via their browser, transcribes the audio using OpenAI's Whisper, generates an intelligent response using a local Ollama LLM (`tinyllama`), and speaks the response back using text-to-speech (`pyttsx3`). It also stores the full conversation history in a PostgreSQL database to maintain context across interactions.

## Architecture & Core Modules

The system is modularized into four primary Python files:

### 1. `app.py` (Flask Server & Routing)
Acts as the central controller connecting the web interface to the backend engines.
- **`GET /`**: Renders the UI and fetches the last 50 messages from the database to display chat history immediately.
- **`POST /listen`**: Receives an audio blob from the browser, saves it temporarily, uses the AI Engine to transcribe it via Whisper, and returns the transcribed text for user confirmation.
- **`POST /confirm_and_send`**: Receives the confirmed text, fetches the entire chat history from the DB, saves the new user message, passes the full context to the AI Engine to generate a response, saves the AI response, and triggers text-to-speech.
- **`POST /delete_history`**: Clears the database history.

### 2. `ai_engine.py` (Voice and LLM Logic)
Handles all Artificial Intelligence tasks including Speech-to-Text (STT), Text-to-Speech (TTS), and Large Language Model (LLM) generation.
- **Whisper Initialization**: Loads the `tiny` Whisper model into memory on startup.
- **TTS Threading**: Uses a dedicated background thread and a `queue.Queue()` for `pyttsx3`. This prevents the TTS engine from blocking the main Flask thread and ensures consecutive audio responses play smoothly without locking up the server.
- **`transcribe_file()`**: Processes the WAV file, extracts text, and passes it through guardrails for sanitization.
- **`generate_response()`**: Merges the system prompt ("You are a helpful healthcare assistant..."), the database chat history, and the new user message. Sends this context to Ollama (`tinyllama`), checks for medical keywords using guardrails, and returns the response.

### 3. `database.py` (PostgreSQL Storage)
Manages persistent storage of the chat history, which is crucial for the LLM's conversational memory.
- Uses `psycopg2` to interface with PostgreSQL.
- **`init_db()`**: Automatically creates the `messages` table (id, role, content, created_at) if it doesn't exist.
- **`get_chat_history(limit)`**: Retrieves past messages. Crucially, it reverses the SQL output to ensure chronological order (oldest to newest) when fed into the LLM context.
- **`save_message()`** & **`clear_db()`**: Utilities for adding and removing records.

### 4. `guardrails.py` (Safety & Validation)
Ensures the application handles inputs safely and provides appropriate disclaimers, essential for a healthcare-themed bot.
- **`sanitize_input()`**: Strips special characters (using regex) to prevent injection or processing errors.
- **`validate_input()`**: Enforces maximum character limits (500 chars) and blocks empty queries.
- **`is_medical_query()`**: Scans user and AI texts against a hardcoded list of `MEDICAL_KEYWORDS` (e.g., medicine, symptom, doctor).
- **`add_medical_disclaimer()`**: If medical keywords are detected in either the input or output, it appends a mandatory disclaimer emphasizing that the AI is not a qualified healthcare professional.

## Data Flow
1. **User Speaks** ➔ Browser sends Audio ➔ Flask `/listen` ➔ Whisper STT ➔ Browser shows Text.
2. **User Confirms** ➔ Browser sends Text ➔ Flask `/confirm_and_send` ➔ DB saves User Text.
3. Flask fetches DB History ➔ `ai_engine` merges context ➔ Ollama LLM generates response.
4. `guardrails` checks for medical terms ➔ appends disclaimer if needed.
5. DB saves AI Text ➔ `ai_engine` pushes text to TTS queue ➔ Browser displays Text.
6. TTS Background Thread speaks the audio.
