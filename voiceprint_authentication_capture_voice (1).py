import sounddevice as sd
import numpy as np

def capture_voice(duration=5, fs=44100):
    print("Recording... Please speak into the microphone.")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='float64')
    sd.wait()  # Wait until recording is finished
    print("Recording complete.")
    return np.squeeze(recording)