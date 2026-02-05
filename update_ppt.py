from pptx import Presentation
import os

ppt_path = "Idea Submission _ AWS AI for Bharat Hackathon.pptx"
output_path = "Idea Submission _ AI Shield.pptx"

if not os.path.exists(ppt_path):
    print(f"Error: {ppt_path} not found.")
    exit(1)

prs = Presentation(ppt_path)

# Data to populate
data = {
    0: { # Slide 1: Title Slide
        "Team Name": "AI Shield",
        "Problem Statement": "The exponential rise of AI-generated voice scams and deepfakes threatening security and trust.",
        "Team Leader Name": "Lead Developer" # Placeholder
    },
    1: { # Slide 2: Idea
        "Brief about the Idea": "A high-performance REST API that analyzes audio patterns to distinguish between human and synthetic voices using advanced deep learning models."
    },
    2: { # Slide 3: Solution
        "Your solution should be able to explain": "Our Deepfake Audio Detection system ingests audio (via API), extracts spectral features, and processes them through a fine-tuned Transformer model to predict authenticity with high confidence."
    },
    3: { # Slide 4: Features
        "List of features": "1. Real-time Audio Analysis\n2. RESTful API Architecture\n3. High Accuracy (Fine-tuned Model)\n4. Detailed Confidence Scoring\n5. Easy Integration (Base64 Support)"
    },
    4: { # Slide 5: Process Flow
        "Process flow": "Client Application -> POST /detect-audio (Base64) -> Server (FastAPI) -> Feature Extraction (Librosa) -> Inference (Transformer) -> Response (Real/Fake)"
    },
    6: { # Slide 7: Architecture
        "Architecture diagram": "Backend: FastAPI (Python)\nML Core: PyTorch & Transformers\nInput Handling: Librosa & SoundFile\nDeployment: Uvicorn"
    },
    7: { # Slide 8: Technologies
        "Technologies to be used": "Programming Language: Python\nFramework: FastAPI\nML Libraries: PyTorch, Transformers, Librosa\nModel: Hemgg/Deepfake-audio-detection"
    }
}

for slide_idx, updates in data.items():
    if slide_idx < len(prs.slides):
        slide = prs.slides[slide_idx]
        for shape in slide.shapes:
            if not hasattr(shape, "text"):
                continue
            
            current_text = shape.text.lower()
            for key, value in updates.items():
                # Heuristic: Check if the shape text roughly matches the placeholder key
                if key.lower() in current_text[:50].lower():
                    # Preserve the label if it looks like "Label: ..."
                    if ":" in shape.text:
                        prefix = shape.text.split(":")[0] + ": "
                        shape.text = prefix + value
                    else:
                        shape.text = value
                    print(f"Updated Slide {slide_idx+1}: {key}")

prs.save(output_path)
print(f"Presentation saved to {output_path}")
