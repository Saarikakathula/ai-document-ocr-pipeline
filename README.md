# AI Document OCR and Labeling Pipeline
This project demonstrates an end-to-end AI pipeline for converting unstructured PDF documents into structured datasets suitable for NLP training.

## Overview
This project implements an AI-powered pipeline that extracts text from PDF documents using OCR and converts labeled annotations into a structured dataset format compatible with DocBank.

The system demonstrates how unstructured documents can be transformed into structured data for NLP tasks.

## Features
- OCR-based text extraction from PDFs
- Document tokenization and structure labeling
- Conversion of annotations into DocBank dataset format
- Simple document summarization

## Tech Stack
- Python
- Tesseract OCR
- PyMuPDF
- JSON
- Docker (optional)

## Project Workflow
PDF Document → OCR Extraction → Token Processing → Label Conversion → Dataset Output

## Folder Structure
OCR_and_Labeling_Pipeline
│
├── app.py
├── convert_docbank.py
├── summarizer.py
│
├── uploads
│   └── sample.pdf
│
└── results
    ├── extracted.json
    └── labeled_docbank.json

## How to Run

1 Install dependencies
pip install pytesseract pymupdf

2 Run OCR extraction
python app.py

3 Convert annotations to DocBank format
python convert_docbank.py

4 Generate document summary
python summarizer.py

## Output
The processed results will be stored in the results folder.

## Future Improvements
- Automatic document classification
- Layout detection using deep learning
- Improved summarization using transformer models


## System Architecture

                +-------------------+
                |   PDF Document    |
                +---------+---------+
                          |
                          v
                +-------------------+
                |   OCR Extraction  |
                |   (Tesseract)     |
                +---------+---------+
                          |
                          v
                +-------------------+
                | Text Tokenization |
                +---------+---------+
                          |
                          v
                +-------------------+
                | Annotation Convert|
                |   DocBank Format  |
                +---------+---------+
                          |
                          v
                +-------------------+
                |  AI Summarizer    |
                +-------------------+


