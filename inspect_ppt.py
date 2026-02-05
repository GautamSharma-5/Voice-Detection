from pptx import Presentation
import os

ppt_path = "Idea Submission _ AWS AI for Bharat Hackathon.pptx"

if not os.path.exists(ppt_path):
    print(f"Error: {ppt_path} not found.")
    exit(1)

prs = Presentation(ppt_path)

print(f"Total Slides: {len(prs.slides)}")

for i, slide in enumerate(prs.slides):
    print(f"\n--- Slide {i+1} ---")
    try:
        title = slide.shapes.title.text if slide.shapes.title else "No Title"
        print(f"Title: {title}")
    except:
        print("Title: <Error reading title>")
    
    for j, shape in enumerate(slide.shapes):
        if hasattr(shape, "text"):
            print(f"  Shape {j}: {shape.text[:50]}...")
