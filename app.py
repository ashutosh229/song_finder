import streamlit as st
import requests

API_URL = "http://127.0.0.1:8080"

st.title("🎵 Music Recognition Demo")

option = st.sidebar.selectbox(
    "Choose Action", ["Add Song", "Identify Song", "Get Song Info"]
)

if option == "Add Song":
    st.header("Add a Song")
    file = st.file_uploader("Upload audio", type=["mp3", "wav"])
    song_id = st.text_input("Song ID")
    artist = st.text_input("Artist")
    genre = st.text_input("Genre")
    name = st.text_input("Song Name")

    if st.button("Add"):
        if file and song_id and artist and genre and name:
            files = {"file": file}
            data = {"song_id": song_id, "artist": artist, "genre": genre, "name": name}
            res = requests.post(f"{API_URL}/songs/add", files=files, data=data)
            st.json(res.json())
        else:
            st.warning("Fill all fields and upload file!")

elif option == "Identify Song":
    st.header("Identify a Song")
    file = st.file_uploader("Upload audio snippet", type=["mp3", "wav"])

    if st.button("Identify"):
        if file:
            files = {"file": file}
            res = requests.post(f"{API_URL}/songs/identify", files=files)
            st.json(res.json())
        else:
            st.warning("Upload a file!")

elif option == "Get Song Info":
    st.header("Get Song Info")
    song_id = st.text_input("Song ID")
    if st.button("Fetch"):
        if song_id:
            res = requests.get(f"{API_URL}/songs/{song_id}")
            st.json(res.json())
        else:
            st.warning("Enter a song ID!")
