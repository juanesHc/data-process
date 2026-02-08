import librosa
import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftfreq
import soundfile as sf

audioFile = "Linda.wav"
y, sr = librosa.load(audioFile, sr = None)
duration = librosa.get_duration(y = y, sr = sr)
channels = 1 if y.ndim == 1 else y.shape[1]

nonSilentIndexes = librosa.effects.split(y, top_db = 30)

filteredAudio = np.concatenate([y[start:end] for start, end in nonSilentIndexes]) if len(nonSilentIndexes) > 0 else y

y_16k = librosa.resample(y, orig_sr = sr, target_sr = 16000)

quantized = np.round(filteredAudio * 127) / 127

N = len(filteredAudio)

yf = fft(filteredAudio)
xf = fftfreq(N, 1/sr)

sf.write("original.wav", y, sr)
sf.write("filtered.wav", filteredAudio, sr)
sf.write("quantized.wav", quantized, sr)

plt.plot(xf[:N//2], np.abs(yf[:N//2]))
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.title("Voice Frequencies Visualization")
plt.show()

plt.figure(figsize=(12, 6))

plt.subplot(2, 1, 1)
plt.plot(np.linspace(0, duration, len(y)), y, color="black")
plt.title("Original Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")

plt.subplot(2, 1, 2)
plt.plot(np.linspace(0, N/sr, N), filteredAudio, color="purple")
plt.title("Filtered Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")

plt.tight_layout()
plt.show()

idx = np.argmax(np.abs(yf[:N//2]))
main_freq = xf[idx]
if main_freq > 252.5:
    reconocimiento = "Kid"
elif main_freq > 172.5:
    reconocimiento = "Girl"
else:
    reconocimiento = "Man"

print("Frequency: ", main_freq, "Hz")
print("Qualification: ", reconocimiento)
