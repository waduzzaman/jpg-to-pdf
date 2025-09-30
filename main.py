from PIL import Image
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from tkinter import Tk
from tkinter.filedialog import askopenfilenames, askdirectory
import os

def jpg_to_pdf(image_paths, output_pdf_path):
    c = canvas.Canvas(output_pdf_path, pagesize=letter)
    page_width, page_height = letter

    for image_path in image_paths:
        try:
            img = Image.open(image_path)
            if img.mode != "RGB":
                img = img.convert("RGB")

            img_width, img_height = img.size
            scale = min(page_width / img_width, page_height / img_height)
            new_width = img_width * scale
            new_height = img_height * scale
            x = (page_width - new_width) / 2
            y = (page_height - new_height) / 2

            c.drawImage(image_path, x, y, width=new_width, height=new_height)
            c.showPage()
        except Exception as e:
            print(f"Error with {image_path}: {e}")

    c.save()
    print(f"PDF created successfully: {output_pdf_path}")

# --- Main program ---
Tk().withdraw()  # Hide the root Tk window

# Step 1: Select multiple images
image_files = askopenfilenames(title="Select JPG images", filetypes=[("JPEG files", "*.jpg;*.jpeg")])

if not image_files:
    print("No images selected.")
else:
    # Step 2: Select folder to save the PDF
    output_folder = askdirectory(title="Select folder to save PDF")
    if not output_folder:
        print("No folder selected. Exiting...")
        exit()

    # Step 3: Ask for PDF filename
    output_filename = input("Enter output PDF filename (without extension): ").strip()
    if not output_filename:
        output_filename = "output"
    if not output_filename.lower().endswith(".pdf"):
        output_filename += ".pdf"

    # Combine folder and filename to full path
    output_pdf_path = os.path.join(output_folder, output_filename)

    # Convert images to PDF
    jpg_to_pdf(image_files, output_pdf_path)
