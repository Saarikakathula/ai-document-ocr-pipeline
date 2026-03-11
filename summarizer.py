import json

with open("results/extracted.json") as f:
    tokens = json.load(f)

# combine text tokens
text = " ".join([t["text"] for t in tokens])

# simple summary: first 300 characters
summary = text[:300]

print("\nDOCUMENT SUMMARY:\n")
print(summary)