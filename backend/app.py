import os
import traceback
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from cv_llm_pareser import CVParserBot, extract_text_from_bytes

app = FastAPI(title="CV Parser API", version="1.0.0")

# CORS - allow frontend origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SYSTEM_MESSAGE = (
    "you are a parser that extracts structured information from CVs."
    "you will be given the text extracted from a CV and you need to extract the information and return it in JSON format according to the CVStructure schema."
    "follow this format strictly and do not add any extra information."
    "be strict about the format and do not add any extra information outside the JSON."
    "no markdown, no explanations, just the JSON. no wrapping in code blocks. no extra text."
)

MODEL_NAME = os.environ.get("OLLAMA_MODEL", "llama3.2:latest")
MAX_TREADS = int(os.environ.get("MAX_THREADS", "16"))
TEMPERATURE = float(os.environ.get("TEMPERATURE", "0.0"))
NUM_CTX = int(os.environ.get("NUM_CTX", "8192"))

cv_parser = CVParserBot(
    system_message=SYSTEM_MESSAGE,
    model=MODEL_NAME,
    max_threads=MAX_TREADS,
    temperature=TEMPERATURE,
    num_ctx=NUM_CTX,

)


@app.get("/api/health")
async def health_check():
    return {"status": "ok", "model": MODEL_NAME}


@app.post("/api/parse")
async def parse_cv(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are accepted.")

    try:
        pdf_bytes = await file.read()
        text = extract_text_from_bytes(pdf_bytes)

        if not text.strip():
            raise HTTPException(
                status_code=422,
                detail="Could not extract any text from the PDF. The file may be image-based or empty.",
            )

        result = cv_parser.parse_cv(text)
        return result.model_dump()

    except HTTPException:
        raise
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Parsing failed: {str(e)}")
