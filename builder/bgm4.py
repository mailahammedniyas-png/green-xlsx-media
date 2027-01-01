"""Variant C: chill lo-fi — Rhodes-style electric piano 7th chords, soft boom-bap, warm bass, 86 BPM."""
import numpy as np
SR = 48000
BPM = 86
BEAT = 60 / BPM
N = lambda m: 440 * 2 ** ((m - 69) / 12)
rng = np.random.default_rng(3)


def rhodes(f, dur, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    mod = 1.2 * np.exp(-t * 3) * np.sin(2 * np.pi * f * t)
    y = np.sin(2 * np.pi * f * t + mod) * np.exp(-t * 1.6) * np.minimum(1, t / 0.005)
    return y * (1 + 0.15 * np.sin(2 * np.pi * 4.5 * t))


def kick(sr=SR):
    t = np.arange(int(0.3 * sr)) / sr
    f = 90 * np.exp(-t * 18) + 42
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 10)


def snare(sr=SR):
    t = np.arange(int(0.22 * sr)) / sr
    n = rng.standard_normal(len(t))
    n = np.convolve(n, np.ones(6) / 6, 'same')
    return (0.7 * n * np.exp(-t * 18) + 0.3 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25))


def hat(sr=SR):
    t = np.arange(int(0.05 * sr)) / sr
    n = np.diff(np.concatenate([[0], rng.standard_normal(len(t))]))
    return n * np.exp(-t * 80)


def bassn(f, dur, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    return np.sin(2 * np.pi * f * t) * np.minimum(1, t / 0.02) * np.exp(-t * 1.5)


# Fmaj7  Em7  Dm7  Cmaj7
PROG = [(41, [64, 65, 69, 72]), (40, [62, 64, 67, 71]), (38, [60, 62, 65, 69]), (36, [59, 60, 64, 67])]
MEL = [[76, None, None, 74, 72, None, None, None], [74, None, 71, None, 72, 74, None, None],
       [77, None, 76, None, 74, None, 72, None], [71, None, 72, None, None, None, None, None]]


def loop(n, sr=SR):
    y = np.zeros(n + sr); bar = 4 * BEAT
    def add(sig, t0, g):
        i = int(t0 * sr)
        if i >= len(y): return
        e = min(len(y), i + len(sig)); y[i:e] += g * sig[:e - i]
    for b in range(int(np.ceil(n / sr / bar)) + 1):
        t0 = b * bar; root, ch = PROG[b % 4]
        for j, m in enumerate(ch):
            add(rhodes(N(m), bar), t0 + j * 0.018, 0.22)
        add(bassn(N(root), bar * 0.9), t0, 0.55)
        for k, g in ((0, .8), (1.5, .5), (2.5, .7)): add(kick(), t0 + k * BEAT, g)
        for k in (1, 3): add(snare(), t0 + k * BEAT + 0.02, 0.35)
        for k in range(8): add(hat(), t0 + k * BEAT / 2 + (0.045 if k % 2 else 0), 0.08 if k % 2 else 0.12)
        if b >= 1:
            for k, m in enumerate(MEL[b % 4]):
                if m: add(rhodes(N(m + 12), BEAT * 1.5), t0 + k * BEAT / 2, 0.18)
    # soft vinyl crackle
    c = np.zeros(len(y)); idx = rng.integers(0, len(y), len(y) // 2500); c[idx] = rng.uniform(-1, 1, len(idx))
    y += 0.02 * np.convolve(c, np.ones(8) / 8, 'same')
    return y[:n]


def bgm(n, sr=SR, level=0.11):
    y = loop(n, sr); y = y / (np.abs(y).max() + 1e-9) * level
    t = np.arange(n) / sr; dur = n / sr
    return (y * np.minimum(1, np.minimum(t / 1.0, (dur - t) / 1.5))).astype(np.float32)


if __name__ == '__main__':
    import soundfile as sf, sys
    y = bgm(int(17 * SR), level=0.7)
    sf.write(sys.argv[1], np.stack([y, y], 1), SR)
