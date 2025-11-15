# api_gateway.py
from fastapi import FastAPI, UploadFile
from services.camera_service import CameraService
from services.recognition_service import RecognitionService
from services.speech_service import SpeechService
from services.history_service import HistoryService

app = FastAPI()
camera = CameraService()
recognition = RecognitionService()
speech = SpeechService()
history = HistoryService()

@app.post("/recognize/")
async def recognize(file: UploadFile):
    path = f"temp_{file.filename}"
    with open(path, "wb") as buffer:
        buffer.write(await file.read())

    obj = recognition.recognize_object(path)
    speech.speak(f"Objeto identificado: {obj}")
    history.save_object(obj)

    return {"objeto": obj}
