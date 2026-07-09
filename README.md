# PolicyLens 🔍

An AI-powered policy document analyser that extracts obligations, 
risks, and entities from any governance or regulatory PDF.

## What it does
- Extracts key obligations (what must be done)
- Identifies risks and violations
- Maps entities (who is responsible for what)

## Built with
- Python, spaCy, FastAPI, pdfplumber

## How to run

1. Install dependencies:
pip install -r requirements.txt
python -m spacy download en_core_web_sm

2. Start the server:
uvicorn main:app --reload

3. Go to:
http://127.0.0.1:8000/docs

Upload any policy PDF (e.g. EU AI Act) and get instant analysis.

## Demo
Tested on the EU AI Act — extracts 200+ obligations and 
identifies key risk clauses across all articles.

## Author
Samiksha Kamble
github.com/Samiksha999