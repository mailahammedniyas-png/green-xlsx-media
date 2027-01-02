from gx import head

CODE = 'tip02'
HDR = 'pro tip'
SLUG = 'alt_enter'
TAG = 'new line'
LINES = [
    "Pro tip.",
    "Want two lines inside one Excel cell? You type the address, press Enter, and Excel jumps to the next cell.",
    "Instead, press Alt Enter. The cursor moves to a new line, inside the same cell.",
    "Now the full address fits in one cell: the street on the first line, the city on the second.",
    "And try this everywhere. In WhatsApp desktop and many other apps, Alt Enter gives you a new line, instead of sending. If it sends, use Shift Enter.",
]
SPEC = dict(hook="Most people don't know this Enter trick.", htxt='Enter jumps to the next cell 😩', open=2,
            speed=0.9, pad=1.1, keep=[1, 2, 3, 4],
            ask_line="Send this to a friend who always sends half messages on WhatsApp.",
            q='Send this to a friend who sends half messages 😄')
CSS = '''<style>
.ae{position:absolute;left:90px;width:900px;border-collapse:collapse;font-family:'DejaVu Sans Mono',monospace;font-size:38px;background:#fff;table-layout:fixed}
.ae td{border:3px solid #bbb;height:86px;padding:10px 20px;vertical-align:top;line-height:1.35}
.ae tr:first-child td{background:#107C41;color:#fff;font-weight:800;font-size:32px;height:70px;vertical-align:middle}
.ae .sel{outline:6px solid #107C41;outline-offset:-6px}
.ae .hl{background:#d8f0e1}
.cur{display:inline-block;width:4px;height:40px;background:#111;vertical-align:-6px;margin-left:2px}
.kk{position:absolute;left:0;right:0;text-align:center}
.kk span{display:inline-block;padding:18px 40px;margin:0 10px;border:5px solid #111;border-bottom-width:12px;border-radius:20px;background:#fff;font-family:'DejaVu Sans Mono',monospace;font-size:64px;font-weight:800}
.kk span.on{background:#107C41;color:#fff;border-color:#0a5a2e}
.kk span.bad{background:#fde8e6;color:#c0392b;border-color:#c0392b}
.lab{position:absolute;left:0;right:0;text-align:center;font-family:'DejaVu Sans Mono',monospace;font-size:42px;font-weight:800;color:#107C41}
.chat{position:absolute;left:90px;width:900px;top:620px;height:470px;border:5px solid #111;border-radius:30px;background:#efeae2;overflow:hidden}
.chat .bar{background:#107C41;color:#fff;font-weight:800;font-size:34px;padding:18px 28px}
.chat .bub{position:absolute;right:30px;top:120px;background:#d9fdd3;border-radius:22px;padding:20px 28px;font-size:38px;line-height:1.35;min-width:300px}
.chat .box{position:absolute;left:24px;right:24px;bottom:22px;background:#fff;border-radius:40px;padding:18px 30px;font-size:36px;color:#111;min-height:70px}
.apps{position:absolute;left:0;right:0;top:1130px;text-align:center}
.apps span{display:inline-block;margin:8px;padding:12px 26px;border-radius:30px;border:4px solid #107C41;color:#107C41;font-weight:800;font-size:34px;background:#fff}
</style>'''


def tbl(p, top, c1='', c2=''):
    return f'''<table class="ae" style="top:{top}px"><tr><td style="width:30%">Customer</td><td>Address</td></tr>
      <tr><td>Ahmed</td><td id="{p}1">{c1}</td></tr><tr><td>Fatima</td><td id="{p}2">{c2}</td></tr></table>'''


def scenes(cue):
    s = []
    s.append((head('the problem', 'Enter jumps', 'to the next cell.') + tbl('ea', 640) + '<div class="kk" style="top:1060px"><span id="eak">Enter</span></div><div class="lab" id="eal" style="top:1240px"></div>', f'''function(L){{
      const t={cue(1, 'type the address')},k={cue(1, 'press Enter')},j={cue(1, 'jumps')};
      const a=L>t?typed('Al Khuwair, Way 3021',L,t,14):'';
      $('ea1').innerHTML=a+(L>t&&L<k?'<span class="cur"></span>':'');
      $('ea1').className=L<k?'sel':'';$('ea2').className=L>k?'sel':'';
      $('eak').className=L>k?'bad':'';$('eal').textContent=L>j?'✗ city goes nowhere':'';$('eal').style.color='#c0392b';}}'''))
    s.append((head('the trick', 'Alt + Enter', 'new line, same cell.') + tbl('eb', 640) + '<div class="kk" style="top:1060px"><span id="ebk1">Alt</span>+<span id="ebk2">Enter</span></div>', f'''function(L){{
      const k={cue(2, 'Alt Enter')},m={cue(2, 'new line')};
      let h='Al Khuwair, Way 3021';if(L>k)h+='<br>';if(L>m)h+=typed('Muscat',L,m,8);
      $('eb1').innerHTML=h+'<span class="cur"></span>';$('eb1').className='sel';
      const on=L>k&&L<k+1.6;$('ebk1').className=on?'on':'';$('ebk2').className=on?'on':'';}}'''))
    s.append((head('result', 'Full address,', 'one cell.') + tbl('ec', 640, 'Al Khuwair, Way 3021<br>Muscat, Oman', 'Ruwi, Street 12<br>Muscat, Oman') + '<div class="lab" id="ecl" style="top:1130px"></div>', f'''function(L){{
      const a={cue(3, 'the street')},b={cue(3, 'the city')};
      $('ec1').className=L>a?'hl':'';$('ec2').className=L>b?'hl':'';
      $('ecl').textContent=L>b?'✓ Alt + Enter · same cell':'';}}'''))
    s.append((head('try this everywhere', 'WhatsApp', '& other apps.') + '''<div class="chat"><div class="bar">WhatsApp desktop</div>
      <div class="bub" id="edb" style="display:none"></div><div class="box" id="edx"></div></div>
      <div class="apps" id="eda"></div><div class="lab" id="edl" style="top:1290px"></div>''', f'''function(L){{
      const w={cue(4, 'WhatsApp')},o={cue(4, 'other apps')},n={cue(4, 'new line')},sh={cue(4, 'Shift Enter')};
      let h='';if(L>w)h=typed('Hi! 👋',L,w,8);if(L>n)h+='<br>'+typed('Meeting at 5 pm',L,n,10);
      $('edx').innerHTML=h;
      const ap=['Teams','Telegram','Google Chat','Slack'];let a='';ap.forEach(function(x,i){{if(L>o+i*0.25)a+='<span>'+x+'</span>';}});$('eda').innerHTML=a;
      $('edl').innerHTML=L>sh?'Alt + Enter · or Shift + Enter':'';}}'''))
    return s
