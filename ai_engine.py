import ollama
import pyttsx3
import threading
import whisper
import os
import guardrails # Ensure you have the guardrails.py file from the previous step

# Configuration
MODEL_NAME = "tinyllama"
WHISPER_SIZE = "tiny"

class VoiceBotEngine:
    def __init__(self):
        print(f"⏳ Loading Whisper '{WHISPER_SIZE}' model...")
        self.stt_model = whisper.load_model(WHISPER_SIZE)
        print("✅ Whisper Loaded!")
        
        # TTS Engine Setup
        import queue
        self.tts_queue = queue.Queue()
        self.tts_thread = threading.Thread(target=self._tts_worker, daemon=True)
        self.tts_thread.start()

    def _tts_worker(self):
        try:
            tts_engine = pyttsx3.init()
            tts_engine.setProperty('rate', 160)
        except Exception as e:
            print(f"⚠️ TTS Init Warning: {e}")
            return

        while True:
            text = self.tts_queue.get()
            if text is None:
                break
            try:
                tts_engine.say(text)
                tts_engine.runAndWait()
            except Exception as e:
                print(f"TTS Error: {e}")
            finally:
                self.tts_queue.task_done()

    def transcribe_file(self, file_path):
        """
        Transcribes a specific audio file using Whisper.
        """
        try:
            print(f"🎧 Transcribing file: {file_path}")
            result = self.stt_model.transcribe(file_path)
            text = result["text"].strip()
            
            # Apply Guardrails (Sanitize)
            return guardrails.sanitize_input(text)
        except Exception as e:
            print(f"Error in transcription: {e}")
            return None

    def generate_response(self, text, history):
        """
        Generates AI response using Ollama with Context History.
        """
        # 1. Validation
        is_valid, error_msg = guardrails.validate_input(text)
        if not is_valid:
            return f"Error: {error_msg}"

        # 2. Prepare Context
        system_prompt = {
            "role": "system",
            "content": "You are a helpful healthcare assistant. Be concise."
        }
        
        # Merge System Prompt + History + Current Message
        # This ensures the LLM has the "Context" you requested
        messages = [system_prompt] + history + [{"role": "user", "content": text}]

        try:
            # 3. Call AI
            response = ollama.chat(model=MODEL_NAME, messages=messages)
            ai_text = response['message']['content']

            # 4. Guardrails (Medical Disclaimer)
            if guardrails.is_medical_query(text) or guardrails.is_medical_query(ai_text):
                ai_text = guardrails.add_medical_disclaimer(ai_text)
            
            return ai_text
        except Exception as e:
            return f"AI Error: {str(e)}"

    def speak(self, text):
        """
        Speak the AI response by adding it to the TTS queue.
        """
        if hasattr(self, 'tts_queue'):
            self.tts_queue.put(text)