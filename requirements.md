# Requirements for AI Shield - Voice Detection System

## 1. Introduction
The **AI Shield** Voice Detection System is a security solution designed to identify AI-generated (deepfake) audio. This document outlines the functional and non-functional requirements for the project submission.

## 2. Functional Requirements

### 2.1. Audio Analysis API
- **Endpoint**: The system must provide a RESTful endpoint (e.g., `POST /detect-audio`) to accept audio data.
- **Input Format**: The API must accept audio files encoded as Base64 strings.
- **Support Formats**: The core processing must support standard audio formats (MP3, WAV) converted to Base64.
- **Response**: The API must return a JSON response containing:
    - `result`: Classification label ("AI_GENERATED" or "HUMAN").
    - `confidence`: A floating-point score (0.0 to 1.0) indicating the certainty of the prediction.

### 2.2. Authentication
- **API Key Security**: The system must enforce API Key authentication via the `x-api-key` header to prevent unauthorized access.
- **Access Control**: Requests with invalid or missing keys must be rejected with a `401 Unauthorized` status.

### 2.3. Audio Preprocessing
- **Normalization**: The system must automatically resample input audio to 16kHz and convert it to mono to match the model's training parameters.
- **File Handling**: The system must handle temporary file creation and rigorous cleanup to prevent storage leaks.

## 3. Non-Functional Requirements

### 3.1. Performance
- **Latency**: The system should provide near real-time inference capabilities suitable for direct integration into consumer applications.
- **Concurrency**: The application should be built on an asynchronous framework (`FastAPI`) to handle concurrent requests efficiently.

### 3.2. Reliability & Accuracy
- **Model**: The system must utilize a pre-trained, state-of-the-art Audio Classification model (e.g., `Deepfake-audio-detection`) to ensure high accuracy.
- **Robustness**: The API must handle errors gracefully (e.g., invalid Base64 strings) and return meaningful error messages (`400/500` codes).

### 3.3. Maintainability
- **Code Structure**: The code must be modular, separating API logic from model inference logic.
- **Dependencies**: All external libraries must be clearly defined in a `requirements.txt` file for reproducible builds.
