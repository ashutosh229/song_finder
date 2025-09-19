import librosa
import numpy as np
import hashlib
from scipy.ndimage import maximum_filter


def load_audio(file_path, sr=22050):
    y, sr = librosa.load(file_path, sr=sr, mono=True)
    
    return y, sr


def preprocess_audio(y):
    return librosa.util.normalize(y)


def compute_spectrogram(y, sr, n_fft=2048, hop_length=512):
    S = np.abs(librosa.stft(y, n_fft=n_fft, hop_length=hop_length))
    return S


def generate_fingerprint(S, threshold=0.7):
    peaks = maximum_filter(S, size=(20, 20)) == S
    coords = np.argwhere(peaks & (S > threshold * S.max()))

    fingerprints = []
    for f, t in coords:
        h = hashlib.sha1(f"{f}-{t}".encode()).hexdigest()
        fingerprints.append((h, f, t))
    return fingerprints
