import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np

fs = 44100  # Sample rate

second = int(input("Enter the time duration in seconds: "))

print("Recording...")

record_voice = sd.rec(int(second * fs), samplerate=fs, channels=2)
sd.wait()

# Convert float32 to int16 for WAV file
record_voice = (record_voice * 32767).astype(np.int16)

write("out.wav", fs, record_voice)

print("Finished... Please check the file.")
