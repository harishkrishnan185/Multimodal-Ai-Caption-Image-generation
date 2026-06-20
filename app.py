from pathlib import Path
import gradio as gr
from PIL import Image

from multimodal import generate_caption, extract_text_from_image


def analyze_image(image: Image.Image):
    if image is None:
        return "Please upload an image.", ""

    caption = generate_caption(image)
    text = extract_text_from_image(image)

    ocr_block = text.strip() if text.strip() else "No clear text detected in the image."

    return caption, ocr_block


with gr.Blocks(title="AI Image Caption Generator") as demo:
    gr.Markdown(
        """
        # AI Image Caption Generator
        **CST015 - Multimodal AI (Text + Image)**

        Upload an image to generate a caption and extract any visible text.
        """
    )

    with gr.Row():
        image_input = gr.Image(type="pil", label="Upload Image")
        with gr.Column():
            caption_output = gr.Textbox(label="Generated Caption", lines=3)
            text_output = gr.Textbox(label="Extracted Text", lines=6)

    btn = gr.Button("Analyze Image")
    btn.click(analyze_image, inputs=image_input, outputs=[caption_output, text_output])

    gr.Examples(
        examples=[
            ["sample_images/dog.jpg"],
            ["sample_images/car.jpg"],
        ],
        inputs=image_input,
    )

if __name__ == "__main__":
    demo.launch()
