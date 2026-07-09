from fastapi import FastAPI, UploadFile, File
import shutil
import os
from ingestion import extract_text
from analyser import extract_obligations, extract_risks, extract_entities

app = FastAPI(title="PolicyLens", description="AI Policy Document Analyser")

@app.get("/health")
def health():
    return {"status": "PolicyLens is running"}

@app.post("/analyse")
async def analyse(file: UploadFile = File(...)):
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    text = extract_text(temp_path)
    obligations = extract_obligations(text)
    risks = extract_risks(text)
    entities = extract_entities(text)
    
    os.remove(temp_path)
    
    return {
        "filename": file.filename,
        "total_obligations": len(obligations),
        "total_risks": len(risks),
        "obligations": obligations[:10],
        "risks": risks[:10],
        "entities": entities
    }