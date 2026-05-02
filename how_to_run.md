# How to Run the Medical Voice Assistant

This guide explains how to set up and run the `medibot` voice assistant locally.

## Prerequisites

Before running the application, ensure you have the following installed on your system:
1. **Python 3.8+**
2. **PostgreSQL** (running locally or remotely)
3. **Ollama** (for running the local LLM)
4. **FFmpeg** (required by Whisper for audio processing)
   - *Windows:* Download from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) or install via `winget install ffmpeg`
   - *Mac:* `brew install ffmpeg`
   - *Linux:* `sudo apt install ffmpeg`

## Step 1: Database Setup

The application uses PostgreSQL to store chat history.
1. Open your PostgreSQL terminal (or pgAdmin).
2. Create a database named `medibot`:
   ```sql
   CREATE DATABASE medibot;
   ```
3. Update the credentials in `database.py`. Open `database.py` and modify the `DB_CONFIG` dictionary to match your local setup:
   ```python
   DB_CONFIG = {
       "dbname": "medibot",
       "user": "postgres", # Replace with your username
       "password": "root", # Replace with your password
       "host": "localhost",
       "port": "5432"
   }
   ```
*(Note: The required `messages` table will be created automatically when the app starts).*

## Step 2: Install Python Dependencies

Create a virtual environment (optional but recommended) and install the necessary Python packages:

```bash
# Create and activate virtual environment (Windows)
python -m venv venv
venv\Scripts\activate

# Install requirements
pip install flask psycopg2-binary ollama openai-whisper pyttsx3
```

## Step 3: Set up Ollama

The AI Engine relies on Ollama running a lightweight model locally.
1. Start the Ollama server if it is not already running.
2. Pull the required `tinyllama` model:
   ```bash
   ollama pull tinyllama
   ```

## Step 4: Run the Application

Once the database is set up and Ollama is running, you can start the Flask server:

```bash
python app.py
```

Wait for the terminal to display `✅ Whisper Loaded!` and `✅ Database initialized successfully.`. 

The application will be accessible in your web browser at:
**http://localhost:5000**
