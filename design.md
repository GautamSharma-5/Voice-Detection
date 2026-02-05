# System Design for AI Shield

## 1. Architecture Overview
The **AI Shield** platform follows a **microservices-based architecture**, utilizing a high-performance REST API to expose deep learning capabilities. The system is designed to be stateless and scalable.

### High-Level Diagram
```mermaid
graph LR
    User[Client Application] -- "HTTPS (Base64 Audio)" --> API[FastAPI Gateway]
    API -- "Raw Audio" --> Preprocessor[Librosa Engine]
    Preprocessor -- "16kHz Tensor" --> Model[Transformer Model]
    Model -- "Logits" --> API
    API -- "JSON (Verdict + Confidence)" --> User
```

## 2. Component Design

### 2.1. API Layer (FastAPI)
- **Framework**: `FastAPI` is chosen for its native async support and automatic OpenAPI documentation.
- **Responsibility**: 
    - Request validation (Pydantic models).
    - API Key verification (`x-api-key` header).
    - Base64 decoding and file orchestration.

### 2.2. Inference Engine
- **Model Architecture**: Uses a Transformer-based `AutoModelForAudioClassification`.
- **Source**: `Hemgg/Deepfake-audio-detection` (Hugging Face).
- **Process**:
    1.  **Ingestion**: Audio bytes written to a secure temporary file.
    2.  **Loading**: `librosa.load()` reads data at 16kHz (Mono).
    3.  **Feature Extraction**: `AutoFeatureExtractor` converts raw waveforms into input tensors.
    4.  **Prediction**: Model computes logits; `Softmax` derives probabilities.

## 3. Data Flow

1.  **Request Initiation**: Client sends a POST request with `audio_base64` and `x-api-key`.
2.  **Validation**: Server verifies the API key against stored secrets.
3.  **Decoding**: The Base64 string is decoded. If valid, it is written to a temp `.mp3` file.
4.  **Processing**:
    - Audio is loaded and resampled.
    - Features are extracted and passed to the model (frozen weights).
5.  **Classification Logic**:
    - If label contains "fake", "spoof", or "generated" -> **AI_GENERATED**.
    - Otherwise -> **HUMAN**.
6.  **Response**: The final classification and confidence score are returned to the client.
7.  **Cleanup**: The temporary file is immediately deleted to free resources.

## 4. Technology Stack
- **Language**: Python 3.9+
- **Web Framework**: FastAPI, Uvicorn
- **Machine Learning**: PyTorch, Transformers (Hugging Face)
- **Audio Processing**: Librosa, SoundFile, NumPy
