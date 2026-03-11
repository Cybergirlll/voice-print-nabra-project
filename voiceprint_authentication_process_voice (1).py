import librosa
import numpy as np

def process_voice(voice_data, sr=44100):
    # Extract features (e.g., MFCCs) from the voice data
    mfccs = librosa.feature.mfcc(y=voice_data, sr=sr, n_mfcc=13)
    # Average the MFCCs over time to get a fixed-size feature vector
    mfccs_mean = np.mean(mfccs, axis=1)
    return mfccs_mean