from fastapi import FastAPI, UploadFile, File
import shutil
from pdf_parser import extract_text
from rag import chunk_text, build_index, retrieve, review_paper

app = FastAPI()

@app.post("/review/")
async def review(file: UploadFile = File(...)):
    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)

    chunks = chunk_text(text)
    index = build_index(chunks)

    relevant = retrieve("review this research paper", index, chunks)

    context = "\n".join(relevant)

    result = review_paper(context)
    print("Review Result:", result)
    return {"review": result}
