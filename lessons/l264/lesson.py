import json
from gx import head

CODE = '2.6.4'
SLUG = 'level2_project'
TAG = 'level 2 project'
LINES = [
    "Lesson forty-two. The Level 2 project: build a daily sales sheet, with every formula you've learned.",
    "Step one. Type your items, the quantity, and the price. Then in the Total column, type equals B2 times C2, and fill it down. Ten times two is twenty.",
    "Step two, vat. Put five percent in one cell, and name it VatRate. Then the price with vat is equals Total times, bracket one plus vat rate. Twenty becomes twenty one.",
    "Step three, profit. Profit is total minus cost. Twenty minus fifteen is five rial of profit.",
    "Step four, margin. Profit divided by total gives the margin: five divided by twenty is twenty five percent. But Tea sold nothing, so its total is zero, and you get the divide by zero error. Wrap it in IFERROR, with zero as the backup. Now it shows zero, not an error.",
    "Last step: a total row with SUM, for the total and the profit. That's it! If you can build this sheet on your own, you have finished Level 2. Next, Level 3: working with data.",
]
SPEC = dict(hook="Can you build this sales sheet on your own? Then you have finished Level 2.",
            htxt='Build this sheet = Level 2 done.', open=4, speed=0.9, pad=1.4, keep=[1, 2, 3, 4, 5],
            ask_line="Built it? Comment done below, and tell me what your shop sells.", q='Built it? Say done!')
CSS = '''<style>
.fb{position:absolute;left:40px;width:1000px;height:96px;background:#fff;border:4px solid #111;border-radius:16px;display:flex;align-items:center;font-family:'DejaVu Sans Mono',monospace;font-size:36px}
.fx{width:90px;flex:none;text-align:center;color:#888;font-style:italic;border-right:3px solid #ddd;height:100%;display:flex;align-items:center;justify-content:center}
.pt{position:absolute;left:40px;width:1000px;border-collapse:collapse;font-family:'DejaVu Sans Mono',monospace;font-size:30px;background:#fff;table-layout:fixed}
.pt td{border:3px solid #bbb;height:80px;text-align:right;padding:0 6px;overflow:hidden;white-space:nowrap}
.pt td:first-child{text-align:left;color:#555}
.pt tr:first-child td{background:#107C41;color:#fff;font-weight:800;text-align:center;font-size:28px}
.pt tr:last-child td{font-weight:800;border-top:5px solid #111}
.pt .hl{background:#d8f0e1}.pt .bad{color:#c0392b;font-weight:800}
.vr{position:absolute;left:740px;width:300px;height:150px;background:#fff;border:4px solid #107C41;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:'DejaVu Sans Mono',monospace}
.vr .n{font-size:30px;color:#107C41;font-weight:800}.vr .v{font-size:56px;font-weight:800}
.lab{position:absolute;left:0;right:0;text-align:center;font-family:'DejaVu Sans Mono',monospace;font-size:40px;font-weight:800}
.badge{position:absolute;left:190px;width:700px;padding:30px 0;text-align:center;background:#107C41;color:#fff;border-radius:28px;font-family:'DejaVu Sans Mono',monospace;font-size:52px;font-weight:800}
</style>'''
HD = ['Item', 'Qty', 'Price', 'Total', 'Cost', 'Profit', 'Margin']
ROWS = [['Rice', '10', '2', '20', '15', '5', '25%'], ['Oil', '4', '3', '12', '9', '3', '25%'], ['Tea', '0', '1', '0', '0', '0', '0%']]
TOT = ['Total', '', '', '32', '24', '8', '25%']


def table(p, top):
    h = '<tr>' + ''.join(f'<td>{x}</td>' for x in HD) + '</tr>'
    for r in range(4):
        h += '<tr>' + ''.join(f'<td id="{p}{r}{c}"></td>' for c in range(7)) + '</tr>'
    return f'<table class="pt" style="top:{top}px">{h}</table>'


def base_js(p, upto):
    return f"for(let r=0;r<3;r++)for(let c=0;c<{upto};c++)$('{p}'+r+c).textContent=R[r][c];$('{p}30').textContent='Total';"


def scenes(cue):
    s = []
    R, T = json.dumps(ROWS), json.dumps(TOT)
    fb = lambda p, top=600: f'<div class="fb" style="top:{top}px"><span class="fx">fx</span><span id="{p}f" style="padding-left:18px"></span></div>'
    s.append((head('step 1', 'Qty ×', 'price.') + fb('pa') + table('pa', 760), f'''function(L){{
      const R={R};const a={cue(1, 'Step one')},t={cue(1, 'Total column')},d={cue(1, 'fill it down')};
      for(let r=0;r<3;r++)for(let c=0;c<3;c++)$('pa'+r+c).textContent=L>a+c*0.6?R[r][c]:'';
      $('pa30').textContent='Total';$('paf').textContent=L>t?typed('=B2*C2',L,t,8):'';
      for(let r=0;r<3;r++){{$('pa'+r+'3').textContent=L>d+r*0.35?R[r][3]:'';$('pa'+r+'3').className=L>d+r*0.35?'hl':'';}}}}'''))
    s.append((head('step 2', 'Add', 'vat.') + fb('pb') + '<div class="vr" id="pbv" style="top:760px"><span class="n" id="pbn">E1</span><span class="v">5%</span></div>' +
              '<div class="lab" id="pbl" style="top:1000px;font-size:64px;color:#107C41"></div>', f'''function(L){{
      const p={cue(2, 'five percent')},n={cue(2, 'name it')},o={cue(2, 'one plus')},b={cue(2, 'becomes twenty one')};
      $('pbv').style.opacity=L>p?1:0;$('pbn').textContent=L>n?'VatRate':'E1';
      $('pbf').textContent=L>o?'=D2*(1+VatRate)':'';$('pbl').textContent=L>b?'20 → 21':'';}}'''))
    s.append((head('step 3', 'Profit =', 'total − cost.') + fb('pc') + table('pc', 760), f'''function(L){{
      const R={R};{base_js('pc', 4)}const t={cue(3, 'total minus cost')},f={cue(3, 'is five')};
      for(let r=0;r<3;r++)$('pc'+r+'4').textContent=L>t-0.5?R[r][4]:'';
      $('pcf').textContent=L>t?'=D2-E2':'';
      for(let r=0;r<3;r++){{$('pc'+r+'5').textContent=L>f+r*0.3?R[r][5]:'';$('pc'+r+'5').className=L>f+r*0.3?'hl':'';}}}}'''))
    s.append((head('step 4', 'Margin +', 'IFERROR.') + fb('pd') + table('pd', 760) + '<div class="lab" id="pdl" style="top:1200px;color:#107C41;font-size:36px"></div>', f'''function(L){{
      const R={R};{base_js('pd', 6)}const m={cue(4, 'twenty five percent')},z={cue(4, 'divide by zero')},w={cue(4, 'Wrap it')},s={cue(4, 'shows zero')};
      $('pdf').textContent=L>w?'=IFERROR(F2/D2, 0)':(L>{cue(4, 'Step four')}?'=F2/D2':'');
      for(let r=0;r<2;r++)$('pd'+r+'6').textContent=L>m+r*0.3?'25%':'';
      $('pd26').textContent=L>s?'0%':(L>z?'#DIV/0!':'');$('pd26').className=L>z&&L<=s?'bad':(L>s?'hl':'');
      $('pdl').textContent=L>s?'no more errors ✓':'';}}'''))
    s.append((head('last step', 'Total row', '& done.') + table('pe', 640) + '<div class="badge" id="peb" style="top:1120px">🏆 Level 2 complete</div>', f'''function(L){{
      const R={R},T={T};{base_js('pe', 7)}const l={cue(5, 'Last step')},f={cue(5, 'finished Level 2')};
      for(let c=1;c<7;c++){{$('pe3'+c).textContent=L>l+0.5+c*0.2?T[c]:'';}}
      $('peb').style.opacity=L>f?1:0;}}'''))
    return s
