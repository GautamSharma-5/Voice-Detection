import os

# Set cache dir to D drive due to low space on C
os.environ['HF_HOME'] = 'D:\\hf_cache'

import base64
import io
import tempfile
import librosa
import numpy as np
import torch
import soundfile as sf
from fastapi import FastAPI, HTTPException, Request, Header, Depends
from pydantic import BaseModel, Field
from transformers import AutoFeatureExtractor, AutoModelForAudioClassification
import uvicorn
from contextlib import asynccontextmanager

# Define Expected Input Schema
class VoiceDetectionRequest(BaseModel):
    audio_base64: str = Field(..., alias="audio_base64_format") # Handling potential specific key name from prompt
    language: str | None = None
    audio_format: str | None = None

# Global variables
model = None
feature_extractor = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global model, feature_extractor
    print("Loading model...")
    try:
        model_id = "Hemgg/Deepfake-audio-detection"
        # Optimize loading: low_cpu_mem_usage might help if accelerate is installed, but simple load is safer
        feature_extractor = AutoFeatureExtractor.from_pretrained(model_id)
        model = AutoModelForAudioClassification.from_pretrained(model_id)
        print("Model loaded successfully.")
    except Exception as e:
        print(f"Error loading model: {e}")
    yield
    # Cleanup if needed
    print("Shutting down")

app = FastAPI(lifespan=lifespan)

async def verify_api_key(x_api_key: str = Header(...)):
    # Define your secret key here. For submission, you can pick any string.
    valid_key = "my_secret_key_123" 
    if x_api_key != valid_key:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return x_api_key

@app.post("/detect-audio")
async def detect_audio(request: VoiceDetectionRequest, api_key: str = Depends(verify_api_key)):
    if not model:
        raise HTTPException(status_code=503, detail="Model not loaded")

    try:
        # Decode base64
        try:
            # Handle if user sends raw string or data URI
            b64_string = request.audio_base64
            if "," in b64_string:
                b64_string = b64_string.split(",")[1]
            audio_bytes = base64.b64decode(b64_string)
        except Exception:
            return {"error": "Invalid base64 string"}

        # Save to temp file
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_audio:
            temp_audio.write(audio_bytes)
            temp_path = temp_audio.name

        try:
            # Preprocess
            # Librosa load might be memory intensive. forcing mono=True
            audio, sr = librosa.load(temp_path, sr=16000, mono=True)
            
            inputs = feature_extractor(audio, sampling_rate=16000, return_tensors="pt", padding=True)

            # Inference
            with torch.no_grad():
                logits = model(**inputs).logits
            
            probs = torch.nn.functional.softmax(logits, dim=-1)
            id2label = model.config.id2label
            predicted_class_id = torch.argmax(logits, dim=-1).item()
            predicted_label = id2label[predicted_class_id]
            confidence = probs[0][predicted_class_id].item()

            # Normalize output
            label_lower = predicted_label.lower()
            if "fake" in label_lower or "spoof" in label_lower or "generated" in label_lower:
                result = "AI_GENERATED"
            else:
                result = "HUMAN"

            return {
                "result": result,
                "confidence": confidence
            }

        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    except Exception as e:
        return {"error": str(e)}

@app.get("/")
def read_root():
    return {"message": "Voice Detection API is running"}

if __name__ == "__main__":
    # Reduced workers to save RAM
    uvicorn.run(app, host="0.0.0.0", port=8000)
