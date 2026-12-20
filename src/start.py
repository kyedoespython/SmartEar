# capture system audio output
import capture_system_or_process_audio as audio_capture
# server + json output
from flask import Flask, jsonify
# ollama local model on server
from ollama import chat
# Groq api
from groq import Groq

app = Flask(__name__)

# start of program
@app.route('/api/initialisation')
class Initialisation:
    def __init__(self, alias, message, summary):
        self.alias = alias
        self.message = message
        self.summary = summary
    
    def get_recording(self):
        # use audio_capture to capture system audio
        return audio_capture.capture()

# Audio processing class for topic-based functions
class AudioProcessing:
    """Handles audio processing functions within the SmartEar application."""
    
    def __init__(self, sample_rate=44100, chunk_size=1024):
        self.sample_rate = sample_rate
        self.chunk_size = chunk_size
        self.is_recording = False
    
    def start(self):
        """Start audio processing."""
        self.is_recording = True
        return f"Audio processing started at {self.sample_rate}Hz"
    
    def stop(self):
        """Stop audio processing."""
        self.is_recording = False
        return "Audio processing stopped"
    
    def process(self, data):
        """Process audio data."""
        if self.is_recording:
            return f"Processed {len(data)} bytes of audio data"
        return "Recording not active"

@app.route('/api/status')
def status():
    return jsonify({'status': 'running', 'service': 'SmartEar'})

# start server
if __name__ == '__main__':
    # Initialize Groq client for AI processing within class
    class AIClient:
        def __init__(self):
            self.groq = Groq()
    
    ai_client = AIClient()
    capture_process = audio_capture.start_capture()
    app.run(debug=True)