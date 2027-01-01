"""green.xlsx reel builder (rebuilt Jan 2027). Usage: python3 gx.py lesson.py preview|full"""
import sys, os, re, json, importlib.util, subprocess, math
import numpy as np, soundfile as sf

ROOT = os.path.dirname(os.path.abspath(__file__))
TTS = os.environ.get('GX_TTS', '/home/claude/tts')
FPS = 30
SR = 24000
FADE = 0.25

SUBS = [
    (r'(?i)equals Total times, bracket one plus vat rate', '=Total*(1+VatRate)'),
    (r'(?i)equals B2 times C2', '=B2*C2'), (r'(?i)B2 times C2', 'B2 × C2'),
    (r'(?i)twenty one', '21'), (r'(?i)twenty five', '25'), (r'(?i)twenty minus fifteen', '20 − 15'),
    (r'(?i)five divided by twenty', '5 ÷ 20'), (r'(?i)Ten times two', '10 × 2'),
    (r'(?i)divide by zero error', '#DIV/0! error'), (r'\bvat\b', 'VAT'), (r'(?i)\bone hundred\b', '100'),
    (r'(?i)\bfifteen\b', '15'), (r'(?i)\btwenty\b', '20'), (r'(?i)\bten\b', '10'), (r'(?i)\bfive\b', '5'),
    (r'(?i)\bzero\b', '0'), (r'(\d+) percent', r'\1%'), (r'green dot x l s x', 'green.xlsx'),
]


def subfix(s):
    for a, b in SUBS:
        s = re.sub(a, b, s)
    return s


def head(lbl, h1, h2, size=96):
    return (f'<div class="hd"><div class="lbl a" data-in=".05">// {lbl}</div>'
            f'<div class="h1 a" data-in=".12" style="font-size:{size}px">{h1}</div>'
            f'<div class="h2 a" data-in=".35">{h2}</div></div>')


def task(*a, **k):
    return ('', None)


BASE_CSS = '''
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:'Inter','Inter Display',sans-serif;color:#111;position:relative;background:#eeeeea}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,#f6f6f3 0%,#efefeb 60%,#e7e7e2 100%)}
.hdr{position:absolute;top:66px;left:60px;right:60px;height:56px;display:flex;align-items:center;justify-content:space-between;z-index:20}
.brand{display:flex;align-items:center;gap:20px;font-family:'DejaVu Sans Mono',monospace;font-weight:700;font-size:32px}
.lg{width:56px;height:56px;border-radius:12px;background:#107C41;position:relative}
.lg i{position:absolute;background:#fff;border-radius:2px}
.htag{font-family:'DejaVu Sans Mono',monospace;font-size:25px;color:#111}.htag span{color:#8a8a86}
.scene{position:absolute;inset:0;opacity:0}
.lbl{position:absolute;left:128px;top:250px;font-family:'DejaVu Sans Mono',monospace;font-size:26px;color:#9a9a95}
.h1{position:absolute;left:124px;right:40px;top:300px;font-weight:700;letter-spacing:-3px;line-height:1.05}
.h2{position:absolute;left:128px;right:40px;top:402px;font-family:'Lora',serif;font-style:italic;font-size:80px;color:#107C41;letter-spacing:-1px}
.sub{position:absolute;left:0;right:0;top:1385px;text-align:center;z-index:15}
.sub span{display:inline-block;background:rgba(38,38,38,.96);color:#fff;font-weight:700;font-size:44px;padding:16px 30px;border-radius:20px;max-width:960px}
.prog{position:absolute;left:60px;right:60px;top:1844px;display:flex;gap:12px;z-index:15}
.prog div{flex:1;height:5px;background:#d6d6d2;border-radius:3px;overflow:hidden}.prog b{display:block;height:100%;width:0;background:#111}
.ban{position:absolute;left:40px;right:40px;top:236px;z-index:12}
.ban span{background:#0b0b0b;color:#fff;font-weight:800;font-size:68px;line-height:1.36;padding:2px 14px;letter-spacing:-1.5px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.band{position:absolute;left:0;right:0;top:200px;height:330px;background:linear-gradient(#efefeb 85%,rgba(239,239,235,0));z-index:11}
.op .hd{display:none}
.cm .cq{position:absolute;left:150px;width:780px;top:620px;background:#fff;border:5px solid #111;border-radius:30px;padding:40px 50px;box-shadow:0 12px 0 #111,0 30px 60px rgba(0,0,0,.1)}
.cm .cq small{display:block;font-size:28px;color:#107C41;font-weight:700;margin-bottom:14px}.cm .cq b{font-size:54px;letter-spacing:-1px;line-height:1.15}
.cm .ty{position:absolute;left:150px;top:1040px;display:flex;align-items:center;gap:16px}
.cm .ty i{width:70px;height:70px;border-radius:50%;background:#e0eee5;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:38px}
.cm .ty span{background:#107C41;color:#fff;font-weight:700;font-size:34px;padding:18px 30px;border-radius:0 30px 30px 30px}
.fo .big{position:absolute;left:412px;top:560px;width:256px;height:256px;border-radius:56px;background:#107C41;box-shadow:0 30px 60px rgba(16,124,65,.3)}
.fo .big i{position:absolute;background:#fff;border-radius:6px}
.fo .ring{position:absolute;left:352px;top:500px;width:376px;height:376px;border-radius:50%;border:3px solid #dcdcd7}
.fo .hn{position:absolute;left:0;right:0;top:900px;text-align:center;font-family:'DejaVu Sans Mono',monospace;font-weight:700;font-size:58px}
.fo .tl{position:absolute;left:0;right:0;top:985px;text-align:center;font-family:'Lora',serif;font-style:italic;font-size:42px;color:#555}
.fo .bt{position:absolute;left:0;right:0;top:1130px;text-align:center}
.fo .bt span{display:inline-block;padding:24px 64px;border-radius:50px;font-weight:700;font-size:42px}
'''

LOGO = lambda s: ''.join(f'<i style="left:{x*s}px;top:{y*s}px;width:{w*s}px;height:{h*s}px"></i>' for x, y, w, h in [(.2, .2, .27, .27), (.53, .2, .27, .27), (.2, .53, .27, .27)]) + f'<i style="left:{.53*s}px;top:{.53*s}px;width:{.27*s}px;height:{.27*s}px;background:transparent;border:{max(2,round(.05*s))}px solid #fff"></i>'


def load(path):
    spec = importlib.util.spec_from_file_location('lesson', path)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, ROOT)
    spec.loader.exec_module(m)
    return m


_K = None


def tts(text, out, speed):
    global _K
    if os.path.exists(out):
        return
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(f'{TTS}/kokoro-v1.0.int8.onnx', f'{TTS}/voices-v1.0.bin')
    a, sr = _K.create(text, voice='af_heart', speed=speed, lang='en-us')
    sf.write(out, a, sr)


def bgm(n, sr=48000):
    t = np.arange(n) / sr
    dur = n / sr
    chords = [[220.0, 277.18, 329.63], [196.0, 246.94, 293.66], [174.61, 220.0, 261.63], [196.0, 246.94, 329.63]]
    y = np.zeros_like(t)
    seg = 4.0
    for k, ch in enumerate(chords * int(dur // (seg * 4) + 2)):
        s0 = k * seg
        if s0 > dur: break
        m = (t >= s0) & (t < s0 + seg + 1.0)
        tt = t[m] - s0
        env = np.minimum(1, tt / 1.2) * np.clip((seg + 1.0 - tt) / 1.5, 0, 1)
        for f in ch:
            y[m] += env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)) / 3
    y = y / (np.abs(y).max() + 1e-9) * 0.06
    fade = np.minimum(1, np.minimum(t / 1.5, (dur - t) / 1.5))
    return (y * fade).astype(np.float32)


def build(path, mode):
    L = load(path)
    out = os.path.join(os.path.dirname(os.path.abspath(path)), 'out')
    os.makedirs(out, exist_ok=True)
    S = L.SPEC
    speed, pad = S.get('speed', 0.9), S.get('pad', 1.4)
    keep = S['keep']
    follow = "Follow green dot x l s x, for one easy Excel lesson, every day."
    spoken = [S['hook']] + [L.LINES[i] for i in keep] + [S['ask_line'], follow]
    shown = [S['hook']] + [L.LINES[i] for i in keep] + [S['ask_line'], "Follow @green.xlsx for one easy Excel lesson, every day."]
    durs = []
    for i, tx in enumerate(spoken):
        f = f'{out}/vo_{i}_{abs(hash((tx, speed))) % 10**8}.wav'
        tts(tx.replace('green dot x l s x', 'green dot x l s x'), f, speed)
        durs.append((f, sf.info(f).duration))
    D = [round(max(d + pad, 3.0), 2) for _, d in durs]
    D[-1] = max(D[-1], 3.6)
    starts = np.concatenate([[0], np.cumsum(D)[:-1]]).tolist()
    total = float(sum(D))
    # cue(line_no, phrase) -> local seconds within that line's scene
    def cue(i, phrase):
        line = L.LINES[i]
        k = line.find(phrase)
        if k < 0:
            raise ValueError(f'cue not found: {phrase!r} in line {i}')
        j = keep.index(i) + 1 if i in keep else None
        d = durs[j][1] if j is not None else 4.0
        return round(0.4 + d * k / len(line), 2)
    sc = L.scenes(cue)
    blocks, fns = [], []
    # opener
    oi = S['open']
    ohtml, ofn = sc[oi - 1]
    od = durs[keep.index(oi) + 1][1] if oi in keep else 8
    blocks.append(f'<div class="scene op" id="sc0">{ohtml}<div class="band"></div><div class="ban"><span>{S["htxt"]}</span></div></div>')
    fns.append((ofn, round(od * 0.55, 2), round(od * 0.45 / max(D[0], 1), 3)))
    for n, i in enumerate(keep):
        h, fn = sc[i - 1]
        blocks.append(f'<div class="scene" id="sc{n + 1}">{h}</div>')
        fns.append((fn, 0, 1))
    n = len(keep) + 1
    blocks.append(f'''<div class="scene cm" id="sc{n}">{head('your turn', 'Comment', 'below 👇')}
      <div class="cq p" data-in=".5"><small>💬 green.xlsx asks</small><b>{S["q"]}</b></div>
      <div class="ty a" data-in="1.1"><i>🙋</i><span>typing…</span></div></div>''')
    fns.append((None, 0, 1))
    blocks.append(f'''<div class="scene fo" id="sc{n + 1}"><div class="ring p" data-in=".1"></div><div class="big p" data-in=".2">{LOGO(256)}</div>
      <div class="hn a" data-in=".5">@green.xlsx</div><div class="tl a" data-in=".7">one easy Excel lesson, every day.</div>
      <div class="bt a" data-in=".9"><span id="fbt" style="background:#107C41;color:#fff">Follow</span></div></div>''')
    fns.append(('function(L){var b=$("fbt");if(L>1.8){b.textContent="Following ✓";b.style.background="#e2e2dd";b.style.color="#111";}}', 0, 1))
    # subtitles
    subs = []
    for k, tx in enumerate(shown):
        words = tx.split()
        chunks, cur = [], []
        for w in words:
            cur.append(w)
            if len(' '.join(cur)) > 26 or w.endswith(('.', '?', '!')) and len(cur) > 2:
                chunks.append(' '.join(cur)); cur = []
        if cur: chunks.append(' '.join(cur))
        d = durs[k][1]; pos = 0; tot = len(tx)
        for c in chunks:
            a = starts[k] + 0.4 + d * pos / tot
            pos += len(c) + 1
            b = starts[k] + 0.4 + d * min(pos, tot) / tot
            subs.append([round(a, 2), round(b + 0.15, 2), subfix(c)])
    for s_ in subs[:-1]:
        pass
    fjs = ',\n'.join('[' + (f'mk({json.dumps(fn)})' if fn else 'null') + f',{o},{k}]' for fn, o, k in fns)
    html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style>{getattr(L, "CSS", "")}</head><body>
<div class="bg"></div>
<div class="hdr"><div class="brand"><div class="lg">{LOGO(56)}</div>green.xlsx</div><div class="htag">{getattr(L, "HDR", "lesson " + L.CODE)} <span>· {L.TAG}</span></div></div>
{''.join(blocks)}
<div class="sub"><span id="subt" style="display:none"></span></div>
<div class="prog">{''.join('<div><b></b></div>' for _ in D)}</div>
<script>
function cl(x){{return Math.max(0,Math.min(1,x));}}
function typed(s,L,t0,cps){{return s.slice(0,Math.max(0,Math.floor((L-t0)*(cps||8))));}}
var ROOTS=[...document.querySelectorAll('.scene')];
function mk(src){{return function(root){{var $=function(id){{return root.querySelector('#'+id);}};return (new Function('$','cl','typed','return '+src))($,cl,typed);}};}}
var FN=[{fjs}];
var BOUND=FN.map(function(f,i){{return f[0]?f[0](ROOTS[i]):null;}});
var ST={json.dumps(starts)},D={json.dumps(D)},SUBS={json.dumps(subs)},TOTAL={total};
var ANIM=ROOTS.map(function(r){{return [...r.querySelectorAll('[data-in]')].map(function(e){{return [e,parseFloat(e.dataset.in),e.classList.contains('p')];}});}});
var BARS=[...document.querySelectorAll('.prog b')];
function render(t){{
  for(var i=0;i<ROOTS.length;i++){{
    var L=t-ST[i];var on=L>-FADE&&L<D[i];var op=0;
    if(L>=0&&L<D[i])op=1;if(i>0&&L>-{FADE}&&L<0)op=1+L/{FADE};if(i<ROOTS.length-1&&L>D[i]-{FADE}&&L<D[i]+0.001)op=Math.min(op,1);
    ROOTS[i].style.opacity=op;if(op<=0)continue;
    var LL=Math.max(0,L)*FN[i][2]+FN[i][1];
    ANIM[i].forEach(function(a){{var x=cl((LL-a[1])/0.35);x=1-Math.pow(1-x,3);a[0].style.opacity=x;a[0].style.transform=a[2]?'scale('+(0.9+0.1*x)+')':'translateY('+(24*(1-x))+'px)';}});
    if(BOUND[i])BOUND[i](LL);
  }}
  var s=null;for(var k=0;k<SUBS.length;k++)if(t>=SUBS[k][0]&&t<SUBS[k][1])s=SUBS[k][2];
  var el=document.getElementById('subt');if(s){{el.style.display='inline-block';el.textContent=s;}}else el.style.display='none';
  for(var j=0;j<BARS.length;j++)BARS[j].style.width=(100*cl((t-ST[j])/D[j]))+'%';
}}
var FADE={FADE};
</script></body></html>'''
    open(f'{out}/reel.html', 'w').write(html)
    json.dump({'D': D, 'starts': starts, 'total': total}, open(f'{out}/timing.json', 'w'))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + f'{out}/reel.html')
        pg.wait_for_timeout(300)
        if mode == 'preview':
            from PIL import Image
            import io
            tiles = []
            for i in range(len(D)):
                t = starts[i] + D[i] - 0.35 if i else 1.2
                pg.evaluate(f'render({t})')
                tiles.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=80))).resize((270, 480)))
            cols = 4; rows = math.ceil(len(tiles) / cols)
            sheet = Image.new('RGB', (270 * cols, 480 * rows), 'white')
            for i, im in enumerate(tiles):
                sheet.paste(im, ((i % cols) * 270, (i // cols) * 480))
            sheet.save(f'{out}/sheet.jpg', quality=85)
            print('D', D, 'total', round(total, 1))
            b.close(); return
        nf = int(total * FPS)
        vid = f'{out}/video_tmp.mp4'
        if os.environ.get('GX_REUSE') and os.path.exists(vid):
            b.close()
        else:
            ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
            for f in range(nf):
                pg.evaluate(f'render({f / FPS})')
                ff.stdin.write(pg.screenshot(type='jpeg', quality=90))
            ff.stdin.close(); ff.wait(); b.close()
    # audio
    sr = 48000
    mix = np.zeros(int((total + 0.5) * sr), np.float32)
    import scipy.signal as ss
    for k, (f, d) in enumerate(durs):
        a, r = sf.read(f, dtype='float32')
        if a.ndim > 1: a = a.mean(1)
        a = ss.resample_poly(a, sr, r).astype(np.float32)
        o = int((starts[k] + 0.4) * sr)
        mix[o:o + len(a)] += a[:len(mix) - o]
    import bgm4
    mix += bgm4.bgm(len(mix), sr, level=0.07)
    mix = mix / max(1e-9, np.abs(mix).max()) * 0.89
    sf.write(f'{out}/audio.wav', np.stack([mix, mix], 1), sr)
    final = f'{out}/green.xlsx_{L.CODE}_{L.SLUG}.mp4'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', vid, '-i', f'{out}/audio.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', final], check=True)
    os.remove(vid)
    print('OUT', final, round(total, 2))


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'preview')
