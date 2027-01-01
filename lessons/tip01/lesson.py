from gx import head

CODE = 'tip01'
HDR = 'pro tip'
SLUG = 'flash_fill'
TAG = 'flash fill'
LINES = [
    "Pro tip.",
    "Stop typing names one by one. Here is a list of full names, and you only want the first names.",
    "Type the first one yourself: Ahmed. Then press Control E.",
    "Excel sees the pattern, and fills the whole column for you, in one second. This is called Flash Fill.",
    "It works for anything with a pattern: last names, phone numbers, or even joining first and last names together.",
]
SPEC = dict(hook="This one shortcut saves hours of typing in Excel.", htxt='Stop typing this by hand ✋', open=3,
            speed=0.9, pad=1.1, keep=[1, 2, 3, 4],
            ask_line="Send this to a friend who still types everything by hand.", q='Send this to a friend who types everything by hand 😄')
CSS = '''<style>
.ff{position:absolute;left:90px;width:900px;border-collapse:collapse;font-family:'DejaVu Sans Mono',monospace;font-size:38px;background:#fff;table-layout:fixed}
.ff td{border:3px solid #bbb;height:78px;padding:0 20px;white-space:nowrap;overflow:hidden}
.ff tr:first-child td{background:#107C41;color:#fff;font-weight:800;font-size:32px}
.ff .hl{background:#d8f0e1;color:#107C41;font-weight:800}
.ff .sel{outline:6px solid #107C41;outline-offset:-6px}
.ghost{color:#9bbfa8}
.kk{position:absolute;left:0;right:0;text-align:center}
.kk span{display:inline-block;padding:18px 40px;margin:0 10px;border:5px solid #111;border-bottom-width:12px;border-radius:20px;background:#fff;font-family:'DejaVu Sans Mono',monospace;font-size:64px;font-weight:800}
.kk span.on{background:#107C41;color:#fff;border-color:#0a5a2e}
.lab{position:absolute;left:0;right:0;text-align:center;font-family:'DejaVu Sans Mono',monospace;font-size:42px;font-weight:800;color:#107C41}
</style>'''
NAMES = [('Ahmed Al Balushi', 'Ahmed'), ('Fatima Said', 'Fatima'), ('Rahul Menon', 'Rahul'), ('Sara Khan', 'Sara'), ('Niyas Ahammed', 'Niyas'), ('Maria Joseph', 'Maria')]


def table(p, top):
    h = '<tr><td style="width:64%">Full name</td><td>First name</td></tr>'
    for i, (a, _) in enumerate(NAMES):
        h += f'<tr><td>{a}</td><td id="{p}b{i}"></td></tr>'
    return f'<table class="ff" style="top:{top}px">{h}</table>'


def scenes(cue):
    s = []
    first = '[' + ','.join(f"'{b}'" for _, b in NAMES) + ']'
    s.append((head('the problem', 'Typing names', 'one by one?') + table('fa', 640), f'''function(L){{
      const t={cue(1, 'only want')};const F={first};
      for(let i=0;i<2;i++)$('fab'+i).textContent=L>t+i*0.9?F[i]:'';}}'''))
    s.append((head('the trick', 'Type one,', 'then Ctrl + E.') + table('fb', 640) + '<div class="kk" style="top:1225px"><span id="fbk1">Ctrl</span>+<span id="fbk2">E</span></div>', f'''function(L){{
      const t={cue(2, 'Ahmed')},k={cue(2, 'Control E')};
      $('fbb0').textContent=L>t?typed('Ahmed',L,t,7):'';$('fbb0').className=L>t?'sel':'';
      const on=L>k;$('fbk1').className=on?'on':'';$('fbk2').className=on?'on':'';}}'''))
    s.append((head('flash fill', 'Excel fills', 'the rest.') + table('fc', 640) + '<div class="lab" id="fcl" style="top:1240px"></div>', f'''function(L){{
      const f={cue(3, 'fills the whole')},n={cue(3, 'Flash Fill')};const F={first};
      $('fcb0').textContent='Ahmed';
      for(let i=1;i<6;i++){{const on=L>f+i*0.12;$('fcb'+i).textContent=on?F[i]:'';$('fcb'+i).className=on?'hl':'';}}
      $('fcl').textContent=L>n?'⚡ Flash Fill · Ctrl + E':'';}}'''))
    s.append((head('works for', 'Any', 'pattern.') + '''<table class="ff" style="top:640px"><tr><td style="width:55%">From</td><td>Flash Fill</td></tr>
      <tr><td>Sara Khan</td><td id="fd0"></td></tr><tr><td>+968 9123 4567</td><td id="fd1"></td></tr><tr><td>Rahul | Menon</td><td id="fd2"></td></tr></table>''', f'''function(L){{
      const a={cue(4, 'last names')},b={cue(4, 'phone numbers')},c={cue(4, 'joining')};
      $('fd0').textContent=L>a?'Khan':'';$('fd1').textContent=L>b?'91234567':'';$('fd2').textContent=L>c?'Rahul Menon':'';
      ['fd0','fd1','fd2'].forEach(function(x,i){{$(x).className=L>[a,b,c][i]?'hl':'';}});}}'''))
    return s
