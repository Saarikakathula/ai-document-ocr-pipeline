import os
os.makedirs("results", exist_ok=True)

import fitz
import json

def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    tokens = []

    for page_num, page in enumerate(doc):
        text = page.get_text()
        words = text.split()

        for word in words:
            label = "Paragraph"

            if word.lower() in ["abstract"]:
                label = "Abstract"
            elif word.lower() in ["introduction", "section"]:
                label = "Section"
            elif word.istitle():
                label = "Title"

            tokens.append({
                "text": word,
                "label": label,
                "page": page_num
            })

    return tokens


data = extract_text("uploads/sample.pdf")

with open("results/extracted.json", "w") as f:
    json.dump(data, f, indent=2)

print("OCR Extraction Completed")