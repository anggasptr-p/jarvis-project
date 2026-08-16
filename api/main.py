from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Jarvis API")

# Format data yang bakal dikirim dari Frontend
class Command(BaseModel):
    text: str

# Jalur buat ngecek server hidup atau mati
@app.get("/")
def home():
    return {"status": "Sistem Jarvis Online, Bos!"}

# Jalur buat nerima perintah
@app.post("/api/command")
def process_command(command: Command):
    # Nanti logika OpenAI masuk sini
    # Sementara kita balikin (echo) teksnya aja buat ngetes
    return {"response": f"Perintah diterima: {command.text}. Gua belum pinter, API Key OpenAI belum dipasang, ler!"}
