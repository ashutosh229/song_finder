from fastapi import FastAPI, UploadFile, File, Form, HTTPException
import tempfile, shutil, os

from utils import (
    load_audio,
    preprocess_audio,
    compute_spectrogram,
    generate_fingerprint,
)
from database import store_fingerprints, match_song, get_song

app = FastAPI(title="Music Recognition API", version="1.0")


@app.post("/songs/add")
async def add_song(
    file: UploadFile = File(...),
    song_id: str = Form(...),
    artist: str = Form(...),
    genre: str = Form(...),
    name: str = Form(...),
):
    try:
        tmp_dir = tempfile.mkdtemp()
        tmp_path = os.path.join(tmp_dir, file.filename)
        with open(tmp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        y, sr = load_audio(tmp_path)
        y = preprocess_audio(y)
        S = compute_spectrogram(y, sr)
        fingerprints = generate_fingerprint(S)

        metadata = {"song_id": song_id, "artist": artist, "genre": genre, "name": name}
        store_fingerprints(song_id, fingerprints, metadata)

        shutil.rmtree(tmp_dir)
        return {"success": True, "message": "Song added", "metadata": metadata}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/songs/identify")
async def identify_song(file: UploadFile = File(...)):
    try:
        tmp_dir = tempfile.mkdtemp()
        tmp_path = os.path.join(tmp_dir, file.filename)
        with open(tmp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        y, sr = load_audio(tmp_path)
        y = preprocess_audio(y)
        S = compute_spectrogram(y, sr)
        fingerprints = generate_fingerprint(S)
        matches = match_song(fingerprints)

        shutil.rmtree(tmp_dir)
        if not matches:
            return {"success": False, "message": "No match found"}
        return {"success": True, "matches": matches}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/songs/{song_id}")
async def get_song_info(song_id: str):
    result = get_song(song_id)
    if not result:
        raise HTTPException(status_code=404, detail="Song not found")
    return {"success": True, "song": result}
