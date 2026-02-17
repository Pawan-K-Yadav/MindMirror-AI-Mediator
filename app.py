from fastapi import FastAPI
from pydantic import BaseModel

from emotion import detect_emotion
from mediator import mediate
from database import SessionLocal, Conversation

app = FastAPI()

class InputData(BaseModel):
    speaker_a: str
    speaker_b: str

@app.post("/mediate")
def resolve_conflict(data: InputData):
    db = SessionLocal()

    emotion_a = detect_emotion(data.speaker_a)
    emotion_b = detect_emotion(data.speaker_b)

    response = mediate(
        data.speaker_a,
        data.speaker_b,
        emotion_a,
        emotion_b
    )

    db.add(Conversation(
        speaker="A",
        message=data.speaker_a,
        emotion=emotion_a
    ))

    db.add(Conversation(
        speaker="B",
        message=data.speaker_b,
        emotion=emotion_b
    ))

    db.commit()

    return {
        "emotion_a": emotion_a,
        "emotion_b": emotion_b,
        "mediation": response
    }
