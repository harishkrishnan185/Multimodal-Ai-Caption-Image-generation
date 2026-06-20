# Mini Project Report

## AI Image Caption Generator

**Course:** CST015 - Multimodal AI (Text + Image)

### Abstract
This project demonstrates a simple multimodal AI system that accepts an image as input and produces text output in the form of a caption. It also attempts OCR-based text extraction from the image, making the project a clear example of image-to-text multimodal processing.

### Introduction
Multimodal AI works with more than one data type. In this project, the image is the primary input modality and text is the output modality. This makes the system suitable for demonstrating practical multimodal understanding.

### Problem Statement
Design a lightweight application that can analyze an uploaded image and generate a useful textual description.

### Objectives
- Accept image input from the user
- Generate a caption for the uploaded image
- Extract visible text from the image when possible
- Present results through a simple interface

### Methodology
The application uses a caption generation pipeline. If the pretrained model cannot be loaded, a fallback caption is generated based on image properties. OCR is used to read any text present in the image.

### System Architecture
- **UI Layer:** Gradio file upload interface
- **Processing Layer:** Caption generation and OCR
- **Output Layer:** Caption and extracted text

### Algorithm
1. Upload an image
2. Load captioning pipeline
3. Generate caption
4. Run OCR
5. Display the results

### Results
The project successfully demonstrates image-to-text transformation and can be used as a base for larger multimodal AI applications.

### Advantages
- Simple to understand
- Easy to run
- Clearly shows multimodal input/output
- Good for a college mini project

### Limitations
- Caption quality depends on pretrained model availability
- OCR depends on system-level Tesseract installation
- Heuristic fallback is basic

### Future Scope
- Add image question answering
- Add object detection
- Add text summarization for OCR output
- Create a more advanced multimodal chatbot

### Conclusion
This project is a small but practical example of multimodal AI. It combines image input with text output and demonstrates the core concept in a simple, GitHub-ready format.

### References
- Hugging Face Transformers Documentation
- Gradio Documentation
- Pillow Documentation
