import requests
import base64
import numpy as np
import soundfile as sf
import io

# Generate a dummy audio file (1 second of silence)
sr = 16000
audio_data = np.random.uniform(-0.1, 0.1, sr) # Random noise
buffer = io.BytesIO()
sf.write(buffer, audio_data, sr, format='MP3')
buffer.seek(0)
audio_base64 = base64.b64encode(buffer.read()).decode('utf-8')

# Send request
url = "http://127.0.0.1:8000/detect-audio"
payload = {"audio_base64": audio_base64}

try:
    response = requests.post(url, json=payload)
    print("Status Code:", response.status_code)
    print("Response:", response.json())
except Exception as e:
    print("Error:", e)
