# AI Image Caption Generator

**Course:** CST015 - Multimodal AI (Text + Image)

A simple multimodal AI project where the user uploads an image and the system generates:
- an image caption
- any visible text extracted from the image

## Features
- Image input
- Text output
- Pretrained captioning model
- OCR text extraction
- Simple Gradio interface

## How it works
1. User uploads an image.
2. The app sends the image to a captioning pipeline.
3. If the model is unavailable, it falls back to a simple heuristic caption.
4. OCR is used to extract visible text from the image.

## Technologies Used
- Python
- Gradio
- Pillow
- Transformers
- PyTorch
- Tesseract OCR wrapper

## Run
```bash
pip install -r requirements.txt
python app.py
```

## Folder Structure
- `app.py`
- `multimodal.py`
- `requirements.txt`
- `README.md`
- `report.md`
- `sample_images/`

## Notes
- The first run may download the pretrained model from Hugging Face.
- If Tesseract is not installed on the system, OCR will simply return blank text.
- The captioning fallback still keeps the app usable.

## Author
Aarish N.S
