from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pdfplumber
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)


@app.post("/extract")
async def extract_text(file: UploadFile = File(...)):
    contents = await file.read()
    pdf = pdfplumber.open(io.BytesIO(contents))

    lines = []
    for page in pdf.pages:
        text = page.extract_text()
        if text:
            lines.extend(text.split("\n"))

    pdf.close()
    return {"lines": lines}
