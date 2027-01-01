"""Cover frame for IG grid: light reel background, green title, a screenshot from the lesson in a card.
Content stays inside the centre 1080x1440 (3:4 grid crop)."""
import sys, os, base64
CSS = '''*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:'Inter',sans-serif;background:radial-gradient(ellipse at 50% 45%,#f8f8f5 0%,#efefeb 60%,#e6e6e1 100%);color:#111;position:relative}
.top{position:absolute;top:300px;left:70px;right:70px;display:flex;justify-content:space-between;align-items:center}
.br{display:flex;align-items:center;gap:18px;font-family:'DejaVu Sans Mono',monospace;font-weight:700;font-size:38px}
.lg{width:64px;height:64px;border-radius:14px;background:#107C41;position:relative}.lg i{position:absolute;background:#fff;border-radius:3px}
.chip{background:#107C41;color:#fff;font-weight:800;font-size:40px;letter-spacing:2px;padding:14px 34px;border-radius:44px;box-shadow:0 6px 0 #0a5a2e;text-transform:uppercase}
.t{position:absolute;left:70px;right:70px;top:420px;font-size:128px;font-weight:800;letter-spacing:-5px;line-height:1;color:#107C41}
.s{position:absolute;left:74px;right:70px;top:690px;font-family:'Lora',serif;font-style:italic;font-size:64px;color:#333}
.shot{position:absolute;left:70px;right:70px;top:820px;border-radius:36px;overflow:hidden;border:5px solid #111;box-shadow:0 14px 0 #111,0 30px 60px rgba(0,0,0,.12);background:#f1f1ee}
.shot img{width:100%;display:block}'''
LG = ''.join(f'<i style="left:{x}px;top:{y}px;width:17px;height:17px"></i>' for x, y in [(13, 13), (34, 13), (13, 34)]) + '<i style="left:34px;top:34px;width:17px;height:17px;background:none;border:4px solid #fff"></i>'


def render(out_png, chip, title, sub, shot_png, y0=560, y1=1360):
    """shot_png: a full 1080x1920 frame from the reel; y0 = top of the region to show."""
    from playwright.sync_api import sync_playwright
    from PIL import Image; import io
    im = Image.open(shot_png).convert('RGB').crop((0, y0, 1080, y1)); bf = io.BytesIO(); im.save(bf, 'PNG')
    b64 = base64.b64encode(bf.getvalue()).decode()
    h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><div class="br"><div class="lg">{LG}</div>green.xlsx</div><div class="chip">{chip}</div></div>
<div class="t">{title}</div><div class="s">{sub}</div>
<div class="shot"><img src="data:image/png;base64,{b64}" ></div></body></html>'''
    p_html = out_png[:-4] + '.html'; open(p_html, 'w').write(h)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + os.path.abspath(p_html)); pg.wait_for_timeout(200); pg.screenshot(path=out_png); b.close()


if __name__ == '__main__':
    a = sys.argv[1:]
    render(a[0], a[1], a[2], a[3], a[4], int(a[5]) if len(a) > 5 else 560)
