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
        text = page.extract_text(layout=True)
        if text:
            for line in text.split("\n"):
                stripped = line.strip()
                if stripped:
                    lines.append(stripped)

    pdf.close()
    return {"lines": lines}
