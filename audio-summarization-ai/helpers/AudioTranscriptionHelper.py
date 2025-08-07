# helpers/AudioTranscriptionHelper.py
import whisper
import os
class AudioTranscriptionHelper:
    def __init__(self, model_name="base"):
        print(f"Loading Whisper model: {model_name}")
        self.model = whisper.load_model(model_name)

    def transcribe(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Audio file not found: {file_path}")
        
        print(f"Transcribing: {file_path}")
        result = self.model.transcribe(file_path)
        return result["text"]
    
    def save_transcription(self, text, save_path):
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        with open(save_path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Saved transcription to: {save_path}")





