# Voice MediBot

A voice-based medical assistant chatbot built with Flask, Whisper, Ollama (Llama3), and PostgreSQL. This application allows users to interact with an AI healthcare assistant using voice input, providing transcribed text, AI-generated responses, and text-to-speech output. It includes safety guardrails to ensure responsible use, especially for medical queries.

## Features

- **Voice Input and Output**: Record audio via the web interface, transcribe it using Whisper, generate AI responses with Llama3 via Ollama, and speak responses using pyttsx3.
- **Chat History**: Stores conversation history in a PostgreSQL database for context-aware responses.
- **Safety Guardrails**: Includes input sanitization, validation, and medical disclaimers to promote safe and responsible interactions.
- **Web Interface**: Simple, responsive UI built with HTML, Tailwind CSS, and JavaScript for recording and displaying chats.
- **Real-time Interaction**: Confirm transcribed text before sending to the AI for processing.

## Prerequisites

- Python 3.8 or higher
- PostgreSQL database
- Ollama installed with Llama3 model
- Microphone access for voice input (browser permission required)

## Installation

1. **Clone the Repository**:
   ```
   git clone <repository-url>
   cd Model_1_Hsuit
   ```

2. **Install Python Dependencies**:
   ```
   pip install flask psycopg2-binary pyttsx3 openai-whisper ollama
   ```

3. **Set Up PostgreSQL Database**:
   - Create a database named `medibot`.
   - Update the database configuration in `database.py` with your PostgreSQL credentials:
     ```python
     DB_CONFIG = {
         "dbname": "medibot",
         "user": "your_username",
         "password": "your_password",
         "host": "localhost",
         "port": "5432"
     }
     ```

4. **Install and Run Ollama**:
   - Download and install Ollama from [ollama.ai](https://ollama.ai).
   - Pull the Llama3 model:
     ```
     ollama pull llama3
     ```

5. **Run the Application**:
   ```
   python app.py
   ```
   The app will run on `http://localhost:5000`.

## Usage

1. Open your browser and navigate to `http://localhost:5000`.
2. Click the microphone button to start recording your voice.
3. Stop recording and review the transcribed text in the confirmation modal.
4. Confirm or retry the transcription.
5. The AI will generate a response, which will be displayed and spoken aloud.
6. View chat history in the interface; clear history if needed.

## Project Structure

- `app.py`: Main Flask application with routes for the web interface and API endpoints.
- `database.py`: Handles PostgreSQL database operations for chat history.
- `ai_engine.py`: Core engine for speech-to-text, AI response generation, and text-to-speech.
- `guardrails.py`: Functions for input sanitization, validation, and safety checks.
- `templates/index.html`: HTML template for the web UI.

## Configuration

- **Database**: Update `DB_CONFIG` in `database.py` with your PostgreSQL details.
- **AI Model**: Change `MODEL_NAME` in `ai_engine.py` if using a different Ollama model.
- **Whisper Model**: Adjust `WHISPER_SIZE` in `ai_engine.py` for different Whisper model sizes (e.g., "tiny", "base", "small").
- **TTS Settings**: Modify TTS properties in `ai_engine.py` for speech rate or voice.

## Dependencies

- Flask: Web framework
- psycopg2-binary: PostgreSQL adapter
- pyttsx3: Text-to-speech engine
- openai-whisper: Speech-to-text model
- Ollama: Local AI model runner
- Tailwind CSS: UI styling (via CDN)

## Safety and Guardrails

This application includes guardrails to ensure safe interactions:
- Input sanitization to remove harmful characters.
- Validation for empty or overly long inputs.
- Detection of medical keywords to append disclaimers.
- All medical-related responses include a standard disclaimer advising users to consult professionals.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make your changes and test thoroughly.
4. Submit a pull request with a clear description.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Disclaimer

This is an AI-powered tool for informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider for medical concerns.
