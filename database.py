# In-memory DB for testing
songs_db = []


def store_fingerprints(song_id, fingerprints, metadata):
    for h, f, t in fingerprints:
        songs_db.append(
            {"song_id": song_id, "hash": h, "freq": f, "time": t, "metadata": metadata}
        )


def match_song(fingerprints):
    matches = []
    for h, _, _ in fingerprints:
        for entry in songs_db:
            if entry["hash"] == h:
                matches.append(entry["metadata"])
    return matches


def get_song(song_id):
    for entry in songs_db:
        if entry["song_id"] == song_id:
            return entry["metadata"]
    return None
