"""music.py: our own emotional piano + pad bed for the minimal-documentary videos (no licence needed).
python3 music.py out.wav seconds [--seed N] [--mood dark|warm|tense]
Felt-piano notes = additive partials with inharmonic stretch, hammer noise and decay; slow arpeggios over a minor progression;
long pad; convolution reverb with a synthetic hall impulse. Deterministic per seed, so every video can get its own variation."""
import sys, wave
import numpy as np

SR = 44100
MOODS = {
    'dark': [('A2', 'A3 C4 E4'), ('F2', 'F3 A3 C4'), ('C3', 'G3 C4 E4'), ('G2', 'G3 B3 D4')],
    'warm': [('C3', 'G3 C4 E4'), ('A2', 'A3 C4 E4'), ('F2', 'F3 A3 C4'), ('G2', 'G3 B3 D4')],
    'tense': [('D3', 'D4 F4 A4'), ('A#2', 'A#3 D4 F4'), ('G2', 'G3 A#3 D4'), ('A2', 'A3 C#4 E4')],
}
NAMES = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}


def hz(n):
    name, octv = n[:-1], int(n[-1]); return 440.0 * 2 ** ((NAMES[name] + 12 * octv - 57) / 12)


def piano(f, dur, vel, rng):
    n = int(dur * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        if fk > 9000: break
        amp = vel * (0.9 ** k) / k ** 0.6
        y += amp * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28)) * np.exp(-t * (1.1 + 0.55 * k) * (f / 260) ** 0.35)
    att = np.minimum(1, t / 0.006); y *= att
    hn = rng.standard_normal(min(n, 600)) * np.exp(-np.arange(min(n, 600)) / 90) * 0.04 * vel
    y[:len(hn)] += hn
    return y * 0.5   # felt: soft


def add(out, x, s):
    s = max(0, s); e = min(len(out), s + len(x))
    if e > s: out[s:e] += x[:e - s]


def reverb(x, seconds=2.6, mix=0.32, rng=None):
    rng = rng or np.random.default_rng(0)
    n = int(seconds * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t * 6.9 / seconds)
    ir = np.convolve(ir, np.ones(12) / 12, 'same'); ir /= np.sqrt((ir ** 2).sum())
    wet = np.fft.irfft(np.fft.rfft(x, len(x) + n) * np.fft.rfft(ir, len(x) + n))[:len(x)]
    return x * (1 - mix) + wet * mix * 1.6


def make(dur, seed=1, mood='dark', bpm=66):
    rng = np.random.default_rng(seed)
    n = int((dur + 4) * SR); out = np.zeros(n)
    prog = MOODS[mood]; beat = 60 / bpm; bar = beat * 4
    order = list(range(len(prog)))
    i, t0 = 0, 0.0
    while t0 < dur + 2:
        bass, chord = prog[order[i % len(order)]]
        notes = chord.split()
        # bass on 1, arpeggio in eighths with small humanised timing
        seq = [bass] + [notes[j % 3] for j in (0, 1, 2, 1, 2, 0, 1)]
        for k, nn in enumerate(seq):
            tt = t0 + k * beat / 2 + rng.normal(0, 0.008)
            vel = (0.55 if k == 0 else 0.30 + 0.08 * rng.random()) * (0.6 if t0 < bar else 1.0)
            if k and rng.random() < 0.12: continue
            add(out, piano(hz(nn), 3.5, vel, rng), int(tt * SR))
        # sparse melody note every second bar
        if i % 2 == 1:
            mel = rng.choice(notes); m = mel[:-1] + str(int(mel[-1]) + 1)
            add(out, piano(hz(m), 4.0, 0.33, rng), int((t0 + beat * 2) * SR))
        # pad
        tt = np.arange(int(bar * SR) + SR) / SR; pad = np.zeros_like(tt)
        for nn in notes:
            f = hz(nn) / 2
            pad += np.sin(2 * np.pi * f * tt) * 0.5 + np.sin(2 * np.pi * f * 1.002 * tt) * 0.5
        env = np.minimum(1, np.minimum(tt / 1.2, (tt[-1] - tt) / 1.2)); pad *= env * 0.028
        add(out, pad, int(t0 * SR))
        t0 += bar; i += 1
    out = reverb(out, rng=rng)
    out = out[:int(dur * SR)]
    fade = int(1.5 * SR); out[:int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR)); out[-fade:] *= np.linspace(1, 0, fade)
    return (out / (np.abs(out).max() + 1e-9) * 0.8).astype(np.float32)


def write(path, y):
    with wave.open(path, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())


if __name__ == '__main__':
    a = sys.argv
    seed = int(a[a.index('--seed') + 1]) if '--seed' in a else 1
    mood = a[a.index('--mood') + 1] if '--mood' in a else 'dark'
    write(a[1], make(float(a[2]), seed, mood))
