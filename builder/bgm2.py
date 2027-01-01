"""Upbeat, bouncy 'widget of the week' style loop: plucky marimba melody, round bass, light kick + shaker. 116 BPM, C major."""
import numpy as np
SR = 48000
BPM = 116
BEAT = 60 / BPM
N = lambda m: 440 * 2 ** ((m - 69) / 12)


def pluck(f, dur, sr=SR, bright=1.0):
    t = np.arange(int(dur * sr)) / sr
    env = np.exp(-t * 7) * np.minimum(1, t / 0.004)
    y = np.sin(2 * np.pi * f * t) + 0.35 * bright * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 18) + 0.2 * np.sin(2 * np.pi * 2 * f * t)
    return y * env


def bass(f, dur, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    env = np.minimum(1, t / 0.01) * np.exp(-t * 3)
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * env


def kick(sr=SR):
    t = np.arange(int(0.25 * sr)) / sr
    f = 110 * np.exp(-t * 20) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 14)


def shaker(sr=SR, seed=[0]):
    rng = np.random.default_rng(seed[0]); seed[0] += 1
    t = np.arange(int(0.07 * sr)) / sr
    n = rng.standard_normal(len(t))
    n = np.diff(np.concatenate([[0], n]))  # brighter
    return n * np.exp(-t * 60)


# chords per bar (4 beats): C  G  Am  F   (MIDI roots)
PROG = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]
# 8-step melody per bar (eighth notes), scale degrees as MIDI; None = rest
MEL = [
    [72, None, 76, 79, None, 76, 74, None],
    [74, None, 79, 74, None, 71, 74, None],
    [76, None, 72, 76, None, 81, 79, None],
    [77, None, 76, 74, None, 72, 74, 76],
]


def loop(n, sr=SR):
    y = np.zeros(n + sr)
    bar = 4 * BEAT
    nb = int(np.ceil(n / sr / bar)) + 1

    def add(sig, t0, g):
        i = int(t0 * sr)
        if i >= len(y): return
        e = min(len(y), i + len(sig)); y[i:e] += g * sig[:e - i]
    for b in range(nb):
        t0 = b * bar
        root, ch = PROG[b % 4]
        for k in range(4):
            add(bass(N(root), BEAT * 0.9), t0 + k * BEAT, 0.5)
            add(kick(), t0 + k * BEAT, 0.55 if k in (0, 2) else 0.3)
        for k in range(8):
            add(shaker(), t0 + k * BEAT / 2 + (BEAT / 4 if k % 2 else 0), 0.05)
            m = MEL[b % 4][k]
            if m and b >= 1:
                add(pluck(N(m), 0.6), t0 + k * BEAT / 2, 0.42)
        for k in (1, 3):  # off-beat chord stabs
            for m in ch:
                add(pluck(N(m), 0.35, bright=0.4), t0 + k * BEAT + BEAT / 2, 0.16)
    return y[:n]


def bgm(n, sr=SR, level=0.11):
    y = loop(n, sr)
    y = y / (np.abs(y).max() + 1e-9) * level
    t = np.arange(n) / sr; dur = n / sr
    return (y * np.minimum(1, np.minimum(t / 1.0, (dur - t) / 1.5))).astype(np.float32)


if __name__ == '__main__':
    import soundfile as sf, sys
    y = bgm(int(16 * SR), level=0.7)
    sf.write(sys.argv[1] if len(sys.argv) > 1 else 'bgm_sample.wav', np.stack([y, y], 1), SR)
