import tiktoken
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from enum import Enum

app = FastAPI(title="App Store Review Analyzer")

# Cargar el codificador o200k_base
ENCODER = tiktoken.get_encoding("o200k_base")

class SeverityLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class ReviewRequest(BaseModel):
    text: str

class TokenMetrics(BaseModel):
    original_tokens: int
    translated_tokens: int
    tokens_saved_per_request: int

class ExtractedErrorData(BaseModel):
    error_type: str
    component: str
    severity: SeverityLevel
    summary_en: str
    summary_es: str

class AnalysisResponse(BaseModel):
    metrics: TokenMetrics
    extracted_data: ExtractedErrorData

@app.post("/api/analyze", response_model=AnalysisResponse)
async def analyze_review(payload: ReviewRequest):
    texto_es = payload.text.strip()
    if not texto_es:
        raise HTTPException(status_code=400, detail="El texto no puede estar vacío.")

    # Simulación de traducción estándar a inglés
    texto_en = "The app crashes unexpectedly every time I try to upload a profile picture from my phone's gallery."

    # Conteo de tokens con o200k_base
    count_es = len(ENCODER.encode(texto_es))
    count_en = len(ENCODER.encode(texto_en))
    saved = count_es - count_en

    return AnalysisResponse(
        metrics=TokenMetrics(
            original_tokens=count_es,
            translated_tokens=count_en,
            tokens_saved_per_request=saved
        ),
        extracted_data=ExtractedErrorData(
            error_type="crash",
            component="profile_picture_upload",
            severity=SeverityLevel.HIGH,
            summary_en="App crashes when uploading profile picture from gallery.",
            summary_es="La app se cierra al subir foto de perfil desde la galería."
        )
    )