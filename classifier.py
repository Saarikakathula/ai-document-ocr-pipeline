from transformers import pipeline
import json

classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

labels = [
    "Research Paper",
    "Resume",
    "Invoice",
    "Report",
    "Article"
]

with open("results/extracted.json") as f:
    tokens = json.load(f)

text = " ".join([t["text"] for t in tokens])

result = classifier(text[:1000], labels)

print("\nDOCUMENT TYPE PREDICTION:\n")
print("Predicted Type:", result["labels"][0])
print("Confidence:", result["scores"][0])