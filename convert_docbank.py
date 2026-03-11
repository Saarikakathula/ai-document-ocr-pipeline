import json

with open("results/extracted.json") as f:
    tokens = json.load(f)

docbank_format = []

for token in tokens:
    entry = {
        "text": token["text"],
        "x0": 0,
        "y0": 0,
        "x1": 0,
        "y1": 0,
        "r": 0,
        "g": 0,
        "b": 0,
        "font_name": "default",
        "label": token["label"],
        "box": [0,0,0,0]
    }

    docbank_format.append(entry)

with open("results/labeled_docbank.json","w") as f:
    json.dump(docbank_format,f,indent=2)

print("Converted to DocBank format")