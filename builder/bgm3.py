"""Variant B: ukulele strums (Karplus-Strong), glockenspiel melody, hand claps on 2 & 4, 122 BPM, F major."""
import numpy as np
SR = 48000
BPM = 122
BEAT = 60 / BPM
N = lambda m: 440 * 2 ** ((m - 69) / 12)
rng = np.random.default_rng(7)


def ks(f, dur, sr=SR, damp=0.996):
    n = int(dur * sr); p = max(2, int(sr / f))
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = damp * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out


def glock(f, dur, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 9)) * np.exp(-t * 4) * np.minimum(1, t / 0.002)


def clap(sr=SR):
    t = np.arange(int(0.18 * sr)) / sr
    n = rng.standard_normal(len(t)); n = np.diff(np.concatenate([[0], n]))
    env = np.exp(-t * 25) + 0.6 * np.exp(-((t - 0.012) * 300) ** 2) + 0.5 * np.exp(-((t - 0.024) * 300) ** 2)
    return n * env


def bassn(f, dur, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    return (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 4) * np.minimum(1, t / 0.01)


PROG = [(41, [65, 69, 72, 77]), (46, [65, 70, 74, 77]), (48, [64, 67, 72, 76]), (41, [65, 69, 72, 77])]
MEL = [[84, None, 81, None, 84, 86, None, 84], [82, None, 86, None, 82, 81, None, None],
       [79, None, 84, None, 79, 76, 79, None], [81, None, 77, 79, 81, None, 84, None]]
_cache = {}


def strum(ch, dur):
    key = (tuple(ch), round(dur, 3))
    if key not in _cache:
        s = np.zeros(int((dur + 0.05) * SR))
        for j, m in enumerate(ch):
            x = ks(N(m), dur); o = int(j * 0.012 * SR); s[o:o + len(x)] += x
        _cache[key] = s / len(ch)
    return _cache[key]


def loop(n, sr=SR):
    y = np.zeros(n + sr); bar = 4 * BEAT
    def add(sig, t0, g):
        i = int(t0 * sr)
        if i >= len(y): return
        e = min(len(y), i + len(sig)); y[i:e] += g * sig[:e - i]
    pat = [(0, 1.0), (1, .6), (1.5, .5), (2.5, .6), (3, .7), (3.5, .5)]  # island strum
    for b in range(int(np.ceil(n / sr / bar)) + 1):
        t0 = b * bar; root, ch = PROG[b % 4]
        for beat, g in pat:
            add(strum(ch, 0.45), t0 + beat * BEAT, 0.55 * g)
        add(bassn(N(root - 12), BEAT * 1.8), t0, 0.5); add(bassn(N(root - 5), BEAT * 1.8), t0 + 2 * BEAT, 0.45)
        for k in (1, 3): add(clap(), t0 + k * BEAT, 0.18)
        if b >= 2:
            for k, m in enumerate(MEL[b % 4]):
                if m: add(glock(N(m), 0.8), t0 + k * BEAT / 2, 0.3)
    return y[:n]


def bgm(n, sr=SR, level=0.11):
    y = loop(n, sr); y = y / (np.abs(y).max() + 1e-9) * level
    t = np.arange(n) / sr; dur = n / sr
    return (y * np.minimum(1, np.minimum(t / 1.0, (dur - t) / 1.5))).astype(np.float32)


if __name__ == '__main__':
    import soundfile as sf, sys
    y = bgm(int(16 * SR), level=0.7)
    sf.write(sys.argv[1], np.stack([y, y], 1), SR)
