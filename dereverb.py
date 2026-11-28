#!/usr/bin/env python3
"""Remove the room echo from a speech file (late-reverb spectral suppression, Lebart et al.) plus a tail gate.

    python3 dereverb.py in.wav out.wav [--rt60 0.5] [--strength 1.0]

The late reverberation at time t is predicted from the signal Td seconds earlier, decayed by the room's RT60,
and subtracted in the spectrum (Wiener-style gain with a floor, smoothed over time and frequency so it does
not "chirp"). Then quiet tails between words are pulled down with a soft expander.
"""
import sys, subprocess
import numpy as np
from scipy.signal import stft, istft
from scipy.ndimage import uniform_filter

def arg(name, default):
    a = sys.argv
    return float(a[a.index(name) + 1]) if name in a else default

def read(path, sr):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(pcm, dtype=np.int16).astype(np.float64) / 32768

def dereverb(x, sr, rt60=0.5, strength=1.0, td=0.05, floor=0.12):
    n = 1024; hop = 256
    f, t, Z = stft(x, sr, nperseg=n, noverlap=n - hop)
    P = np.abs(Z) ** 2
    Ps = uniform_filter(P, size=(1, 3))                      # a little temporal smoothing of the power
    d = int(round(td * sr / hop)); delta = 3 * np.log(10) / rt60
    late = np.zeros_like(Ps); late[:, d:] = np.exp(-2 * delta * td) * Ps[:, :-d] if d > 0 else Ps
    # recursive: reverb keeps decaying from every earlier frame
    a = np.exp(-2 * delta * hop / sr)
    for k in range(d + 1, Ps.shape[1]): late[:, k] = np.maximum(late[:, k], a * late[:, k - 1])
    G = 1 - strength * late / (Ps + 1e-12)
    G = np.clip(G, floor, 1.0)
    G = uniform_filter(G, size=(3, 3))                       # smooth to avoid musical noise
    _, y = istft(Z * G, sr, nperseg=n, noverlap=n - hop)
    y = y[:len(x)]
    # soft expander on the envelope: pull the gaps between words down
    env = np.sqrt(uniform_filter(y ** 2, size=int(0.02 * sr)) + 1e-12)
    thr = np.percentile(env, 90) * 0.06
    g = np.clip(env / thr, 0, 1) ** 1.5
    g = uniform_filter(g, size=int(0.015 * sr))
    return y * np.maximum(g, 0.05)

def main():
    src, dst = sys.argv[1], sys.argv[2]; sr = 24000
    x = read(src, sr)
    y = dereverb(x, sr, arg('--rt60', 0.5), arg('--strength', 1.0))
    y = y / (np.abs(y).max() + 1e-9) * 0.9
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-', dst],
                   input=(y * 32767).astype(np.int16).tobytes(), check=True)

if __name__ == '__main__':
    main()
