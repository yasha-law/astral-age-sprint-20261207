"""Synthesize an original 30-second ambient audio track.

Soft synth pad (slow-attack chord progression) plus sparse pentatonic
chimes. All frequencies are generated mathematically; no samples,
no borrowed music. Output: 16-bit stereo WAV, 44100 Hz.
"""
import math
import wave

import numpy as np

SR = 44100
DUR = 30.0
N = int(SR * DUR)
t = np.arange(N) / SR

# Chord progression: Am9 -> Fmaj7 -> Cmaj7 -> G6, each 7.5 s.
# Frequencies (Hz) of chord tones.
CHORDS = [
    [110.00, 164.81, 246.94, 293.66, 329.63],  # A2 E3 B3 D4 E4 (Am9)
    [87.31, 174.61, 220.00, 261.63, 329.63],  # F2 F3 A3 C4 E4 (Fmaj7)
    [130.81, 196.00, 246.94, 293.66, 329.63],  # C3 G3 B3 D4 E4 (Cmaj7)
    [98.00, 196.00, 246.94, 293.66, 329.63],   # G2 G3 B3 D4 E4 (G6)
]
SEG = DUR / len(CHORDS)

pad = np.zeros(N)
for ci, chord in enumerate(CHORDS):
    start = int(ci * SEG * SR)
    end = int((ci + 1) * SEG * SR) if ci < len(CHORDS) - 1 else N
    seg_t = t[start:end]
    # Smooth crossfade in/out over 1.5 s at segment edges.
    env = np.ones(end - start)
    fade = int(1.5 * SR)
    env[:fade] = 0.5 - 0.5 * np.cos(np.pi * np.arange(fade) / fade)
    env[-fade:] = 0.5 + 0.5 * np.cos(np.pi * np.arange(fade) / fade)
    for f in chord:
        # Fundamental + soft 2nd/3rd harmonics, slow beating via detune.
        pad[start:end] += (
            0.10 * np.sin(2 * np.pi * f * seg_t)
            + 0.05 * np.sin(2 * np.pi * (f * 2.003) * seg_t)
            + 0.02 * np.sin(2 * np.pi * (f * 3.001) * seg_t)
        ) * env
    # Gentle low-frequency swell.
    pad[start:end] *= 1.0 + 0.15 * np.sin(2 * np.pi * 0.07 * seg_t + ci)

# Sparse pentatonic chimes (A C D E G) at chosen times.
CHIMES = [
    (2.0, 880.00), (5.5, 659.25), (9.0, 1046.50), (12.5, 783.99),
    (16.0, 880.00), (19.5, 1318.51), (23.0, 659.25), (26.5, 1046.50),
]
chime = np.zeros(N)
for onset, f in CHIMES:
    i0 = int(onset * SR)
    length = int(3.5 * SR)
    i1 = min(N, i0 + length)
    ct = t[i0:i1] - onset
    decay = np.exp(-ct * 1.6)
    chime[i0:i1] += (
        0.16 * np.sin(2 * np.pi * f * ct)
        + 0.06 * np.sin(2 * np.pi * f * 2.0 * ct)
        + 0.02 * np.sin(2 * np.pi * f * 3.0 * ct)
    ) * decay

mix = pad + chime
# Normalize to -3 dBFS peak.
peak = np.max(np.abs(mix))
mix = mix / peak * 0.7071
# Gentle overall fade in/out.
fade_n = int(1.0 * SR)
mix[:fade_n] *= np.linspace(0, 1, fade_n)
mix[-fade_n:] *= np.linspace(1, 0, fade_n)

stereo = np.stack([mix, mix], axis=1)
pcm = (stereo * 32767).astype(np.int16)
with wave.open("audio.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("audio.wav written:", N / SR, "seconds")
