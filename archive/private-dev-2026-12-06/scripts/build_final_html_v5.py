# SCRIPT: ERDOS30_HTML_V5_01
# Builds the final HTML edition of "Erdős Problem 30: What the Ruler Must Keep" (version 5) as one
# self-contained file: pandoc body of erdos30_ruler_v3.tex (MathML), LaTeX numbering carried over from the
# .aux file so the HTML and the PDF agree, the dark plates embedded, the VOTKP-edition look (fonts reused from
# the VOTKP v3.4A HTML), a live Singer clock (hero art and an explorer) driven by the real trace-zero sets.
import re, json, base64, subprocess, pathlib, html

ROOT = pathlib.Path("/home/claude/periodic-primes-private/research/erdos30-full-paper-2026-12-05")
P = ROOT / "paper"
TEX = P / "erdos30_ruler_v5.tex"
AUX = P / "erdos30_ruler_v5.aux"
OUTF = P / "erdos30_ruler_v5.html"
FONTS = open("/tmp/fonts.css").read()
SINGER = json.load(open(ROOT / "outputs" / "singer_sets.json"))

# ---------- 1. pandoc body ----------
src = TEX.read_text()
src = src.replace("_light.png", "_dark.png").replace(r"$^\S$", r"\textsuperscript{\S}")
tmp = pathlib.Path("/tmp/v3html.tex"); tmp.write_text(src)
raw = subprocess.run(["pandoc", str(tmp), "-s", "--toc", "--toc-depth=2", "-N", "--section-divs", "--mathml",
                      "--resource-path", str(P)], capture_output=True, text=True, check=True).stdout

# ---------- 2. numbering from LaTeX ----------
aux = AUX.read_text()
num = dict(re.findall(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}", aux))
# refs
def fixref(m):
    lab, txt = m.group(1), m.group(2)
    n = num.get(lab)
    if n is None: return m.group(0)
    if lab.startswith("eq:"): n = f"({n})"
    return f'data-reference="{lab}">{n}</a>'
raw = re.sub(r'data-reference="([^"]*)">([^<]*)</a>', fixref, raw)
# theorem-like headers: <div id="thm:x" class="theorem">\n<p><strong>Theorem 10</strong>
def fixthm(m):
    lab, cls, name = m.group(1), m.group(2), m.group(3)
    n = num.get(lab)
    return m.group(0) if n is None else f'<div id="{lab}" class="{cls}">\n<p><strong>{name} {n}</strong>'
raw = re.sub(r'<div id="([^"]+)" class="([a-z]+)">\s*<p><strong>([A-Z][a-z]+(?: problem)?) [0-9.]+</strong>', fixthm, raw)
# sections: appendix letters. pandoc keeps counting; LaTeX uses A, B, ...
body = raw[raw.index("<body>") + 6: raw.index("</body>")]
app_ids = [k for k in num if k.startswith("app:") and re.fullmatch(r"[A-Z]", num[k])]
pmap = {}
for k in app_ids:
    m = re.search(r'<section id="%s" class="level1[^"]*" data-number="(\d+)"' % re.escape(k), body)
    if m: pmap[m.group(1)] = num[k]
def renum(s):
    def f(m):
        n = m.group(1); head, _, tail = n.partition(".")
        return m.group(0).replace(n, pmap[head] + ("." + tail if tail else ""), 1) if head in pmap else m.group(0)
    s = re.sub(r'<span\s+class="header-section-number">([0-9.]+)</span>', f, s)
    s = re.sub(r'<span\s+class="toc-section-number">([0-9.]+)</span>', f, s)
    return s
body = renum(body)
body = re.sub(r'(<h[456][^>]*>)<span\s+class="header-section-number">[0-9.]+</span>\s*', r'\1', body)

# split pieces out of pandoc's body
toc = re.search(r'<nav id="TOC" role="doc-toc">.*?</nav>', body, re.S).group(0)
body = body.replace(toc, "")
hdr = re.search(r'<header id="title-block-header">.*?</header>', body, re.S).group(0)
_h0 = hdr.index('<div class="abstract">'); _h1 = hdr.rindex('</div>')
abstract = hdr[_h0:_h1 + 6]
body = body.replace(hdr, "")
toc = toc.replace('<nav id="TOC" role="doc-toc">', '<nav id="TOC" role="doc-toc"><p class="toc-title">Contents</p><ul class="toc-top"><li><a href="#abstract-card">Abstract</a></li><li><a href="#live-clock">Live plate: the Singer clock</a></li></ul>')

# embed images
def emb(m):
    f = P / m.group(1)
    b = base64.b64encode(f.read_bytes()).decode()
    return f'src="data:image/png;base64,{b}"'
body = re.sub(r'src="([^"]+\.png)"', emb, body)
# figures: click to enlarge
body = re.sub(r'<figure( id="[^"]*")?>', lambda m: '<figure' + (m.group(1) or "") + ' class="plate">', body)

# ---------- 3. page parts ----------
key_numbers = [
    ("2√2/3", "certified record for the N<sup>1/4</sup> constant, 5 Dec 2026 (Umaru, Lean)"),
    ("0.94292", "our replayed diameter certificate, valid for every k ≥ 85"),
    ("1 200 222", "largest gap through 0 at q = 32 768; full records to q = 16 384"),
    ("0.3619 √q", "two-window floor 3q/2 + ((5−2√2)/6)√q under every planar gap"),
    ("236 / 4159", "orbit-tree coefficients against a full row, q = 64"),
    ("34 faces", "the five-mark wall solid: 17 wall directions, C(k+1,4)+k−3 in general"),
    ("40 → 39", "a locked eight-mark ruler shortens after one step that only rearranges it"),
    ("D = R + S", "every ruler length is a rank book plus a slack book; S = 0 at a largest-gap cut"),
    ("5 → 6", "at L = 14 keeping labels forces a sixth short gap"),
    ("1/4", "the exponent: unmoved since 1941"),
]
kn = "".join(f'<div class="kn"><div class="kn-v">{v}</div><div class="kn-t">{t}</div></div>' for v, t in key_numbers)

hero = f'''
<header class="hero" id="top">
  <canvas id="heroclock" aria-hidden="true"></canvas>
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="hero-text">
    <p class="caps author">Jeromie Beasley</p>
    <h1 class="title"><span class="t-main">Erdős 30</span><span class="t-sub">What the Ruler<br>Must Keep</span></h1>
    <p class="tagline">Upper certificates and their walls · Singer gaps through the projective plane · the doubling fixed point</p>
  </div>
  <p class="hero-note" aria-hidden="true">The art is the object: the trace-zero Singer set at q = 64 under a continuously turning dilate. Every time the dilate doubles, the 65 marks land back on the same set, because 2D = D.</p>
</header>
<div class="titlemeta" id="abstract-card">
  <p class="subtitle">Erdős Problem 30: What the Ruler Must Keep — version 5</p>
  <p class="date">Version 5 — 5 December 2026 — Central time — developed with AI assistance — not refereed</p>
  <div class="keynums">{kn}</div>
  {abstract}
</div>'''

clock_section = '''
<section id="live-clock" class="level1 liveplate">
<h1>Live plate: the Singer clock</h1>
<p>This is the paper's object, computed in your browser from the real trace-zero Singer sets
<span class="nowrap">D ⊂ ℤ<sub>v</sub></span>, <span class="nowrap">v = q² + q + 1</span>, for q = 16 to 256 (the same sets the scripts build). Pick q and a unit u; the clock draws the dilate uD on the circle. The gold arc is the largest cyclic gap G; the white tick is the residue 0, which doubling fixes; the dashed arc is one window of length r = ⌈(v/k) ln k⌉. Every readout is recomputed from the marks: the difference census proves the set is Sidon each time.</p>
<div class="clockwrap">
  <canvas id="explorer" width="760" height="760"></canvas>
  <div class="panel">
    <label>q <select id="qsel"></select></label>
    <label>unit u <input id="uin" type="number" min="1" step="1"></label>
    <input id="uslide" type="range" min="0" max="100" value="0" aria-label="unit index">
    <div class="btns">
      <button id="brec">record dilate</button>
      <button id="bone">unit 1</button>
      <button id="bmin">least dilate</button>
      <button id="brand">random</button>
      <button id="bplay">play dilates</button>
      <button id="bfly">turn the dilate</button>
    </div>
    <table class="ro"><tbody>
      <tr><th>modulus v</th><td id="ro_v"></td></tr>
      <tr><th>marks k</th><td id="ro_k"></td></tr>
      <tr><th>unit u</th><td id="ro_u"></td></tr>
      <tr><th>largest gap G</th><td id="ro_G"></td></tr>
      <tr><th>window r</th><td id="ro_r"></td></tr>
      <tr><th>G / r</th><td id="ro_ratio"></td></tr>
      <tr><th>empty starts (G − r)</th><td id="ro_empty"></td></tr>
      <tr><th>0 inside the largest gap</th><td id="ro_zero"></td></tr>
      <tr><th>gaps of length 1 and 2</th><td id="ro_small"></td></tr>
      <tr><th>2·(uD) = uD</th><td id="ro_dbl"></td></tr>
      <tr><th>Sidon (all differences once)</th><td id="ro_sidon"></td></tr>
      <tr><th>record over all dilates</th><td id="ro_rec"></td></tr>
    </tbody></table>
    <p class="hint">"Least dilate" scans every unit (for q = 256 that is about 37 000 dilates; a second or so). "Turn the dilate" lets u run continuously from 1 to 2: the marks fly and land back on the same set.</p>
  </div>
</div>
</section>'''

CSS = r'''
:root{
  --night:#03050c; --panel:rgba(5,8,20,.80); --cream:#f3ead8; --ink:#e6dfcd; --muted:#b9b3a4;
  --gold:#e2bd6c; --gold2:#f0d495; --mesh:#7fa6e8; --violet:#9d86f0;
  --line:rgba(140,168,240,.17); --gline:rgba(226,189,108,.34);
  --serif:'EB Garamond',Georgia,'Times New Roman',serif;
  --display:'Cormorant Garamond','EB Garamond',Georgia,serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;background:var(--night)}
h4,h5,h6{font-size:1.15rem;color:var(--gold2);margin:1.2em 0 .3em}
body{margin:0 auto;max-width:1580px;padding:22px 30px 90px;color:var(--ink);font:19px/1.72 var(--serif);
  font-variant-numeric:oldstyle-nums proportional-nums;background:transparent;position:relative}
#bg{position:fixed;inset:0;z-index:-2;width:100vw;height:100vh;display:block}
body::before{content:"";position:absolute;inset:0 12px;z-index:-1;background:linear-gradient(180deg,rgba(3,5,12,0) 0,rgba(4,7,17,.66) 900px);border-radius:24px;pointer-events:none}
td,th,table{font-variant-numeric:lining-nums tabular-nums}
.hero{position:relative;overflow:hidden;border:1px solid rgba(226,189,108,.32);border-radius:22px;min-height:clamp(320px,38vw,520px);background:var(--night);box-shadow:0 24px 60px rgba(0,0,0,.5);margin:6px 0 0}
#heroclock{position:absolute;inset:0;width:100%;height:100%;display:block}
.hero-shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(3,5,12,.94) 0,rgba(3,5,12,.72) 30%,rgba(3,5,12,.06) 58%,transparent);pointer-events:none}
.hero-text{position:relative;padding:clamp(22px,4vw,48px) clamp(20px,4.4vw,58px);max-width:660px}
.hero .caps{font:500 clamp(.72rem,1.1vw,.95rem)/1 var(--display);letter-spacing:.28em;text-transform:uppercase;color:var(--cream);margin:0 0 clamp(26px,5vw,70px);opacity:.92}
.hero h1.title{margin:0;padding:0;border:0;color:var(--cream);font-family:var(--display);font-weight:500;text-shadow:0 2px 18px rgba(0,0,0,.6)}
.hero h1 .t-main{display:block;font-size:clamp(3.2rem,9vw,7.6rem);line-height:.95;letter-spacing:.01em}
.hero h1 .t-sub{display:block;font-size:clamp(1.45rem,3.3vw,2.9rem);line-height:1.12;margin-top:.22em}
.hero .tagline{font:500 clamp(.95rem,1.5vw,1.25rem)/1.35 var(--display);letter-spacing:.05em;color:#c9d4ea;margin:clamp(18px,3vw,34px) 0 0;max-width:30em}
.hero-note{position:absolute;right:20px;bottom:12px;max-width:430px;margin:0;font:italic 500 .86rem/1.35 var(--display);color:rgba(230,223,205,.62);text-align:right}
@media (max-width:640px){.hero-shade{background:linear-gradient(90deg,rgba(3,5,12,.92),rgba(3,5,12,.5))}.hero-note{display:none}}
.titlemeta{margin:18px 0 26px;padding:22px 30px;border:1px solid var(--line);border-radius:18px;background:var(--panel)}
.titlemeta p.subtitle{font:italic 500 1.5rem/1.35 var(--display);color:var(--gold2);margin:.1em 0 .35em}
.titlemeta p.date{font:500 .98rem var(--serif);letter-spacing:.05em;color:var(--muted);margin:0 0 1em}
.keynums{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:8px 0 18px}
.kn{border:1px solid var(--gline);border-radius:14px;padding:12px 14px;background:linear-gradient(160deg,rgba(30,44,96,.55),rgba(5,8,20,.7))}
.kn-v{font:600 1.7rem/1.1 var(--display);color:var(--gold2);font-variant-numeric:lining-nums}
.kn-t{font-size:.86rem;line-height:1.35;color:var(--muted);margin-top:4px}
.abstract{border-top:1px solid var(--line);padding-top:6px}
.abstract-title{font:600 1.35rem var(--display);color:var(--gold2);text-align:left;margin:.6em 0 .2em}
nav#TOC{position:sticky;top:14px;float:left;width:300px;max-height:calc(100vh - 28px);overflow:auto;margin:0 24px 30px 0;padding:16px;border:1px solid var(--line);border-radius:18px;background:rgba(4,7,17,.90);box-shadow:0 14px 34px rgba(0,0,0,.4);font:14px/1.38 var(--serif)}
nav#TOC .toc-title{font:600 1.15rem var(--display);color:var(--gold2);margin:0 0 6px;letter-spacing:.04em}
nav#TOC ul{list-style:none;padding-left:11px;margin:0}
nav#TOC>ul{padding-left:0}
nav#TOC li{margin:3px 0}
nav#TOC a{color:var(--ink);text-decoration:none;display:block;padding:3px 6px;border-radius:6px}
nav#TOC a:hover,nav#TOC a.here{color:var(--gold2);background:rgba(226,189,108,.10)}
.toc-section-number{color:var(--gold);margin-right:.35em}
body>p,body>section,body>div:not(.titlemeta):not(#lightbox):not(#status-bar){margin-left:324px}
section.level1{border:1px solid var(--line);border-radius:18px;background:var(--panel);padding:20px 30px 28px;margin-top:24px;margin-bottom:24px;box-shadow:0 14px 40px rgba(0,0,0,.30)}
section.level1 section{margin-left:0}
h1,h2,h3,h4,h5{font-family:var(--display);font-weight:600;letter-spacing:.005em;scroll-margin-top:18px}
h1{color:var(--cream);font-size:2.35rem;border-bottom:1px solid var(--gline);padding-bottom:.2em;margin-top:.6em}
h2{color:var(--gold2);font-size:1.8rem;border-bottom:1px solid var(--line);padding-bottom:.15em;margin-top:1.6em}
h3{color:var(--cream);font-size:1.42rem}
.header-section-number{color:var(--gold);margin-right:.4em}
p,li{color:var(--ink)}
strong{color:var(--cream)}
a{color:var(--mesh)} a:hover{color:#cfe0ff}
.smallcaps{font-variant:small-caps;letter-spacing:.04em;color:var(--gold);font-size:.95em}
.theorem,.lemma,.proposition,.corollary,.definition,.openproblem,.remark{border-left:3px solid var(--gold);background:rgba(93,127,208,.09);padding:6px 16px;margin:1.1em 0;border-radius:0 12px 12px 0}
.openproblem{border-left-color:var(--violet)}
.proof{border-left:2px solid var(--line);padding:2px 14px;margin:.6em 0 1.2em;color:var(--ink)}
table{border-collapse:collapse;display:block;overflow:auto;max-width:100%;margin:16px 0 22px;background:rgba(6,10,24,.70);border:1px solid var(--line);border-radius:10px;font-size:.88em}
th,td{padding:7px 10px;border-bottom:1px solid rgba(140,168,240,.12);vertical-align:top}
th{color:var(--gold2);background:rgba(30,44,96,.92);text-align:left}
tr:nth-child(even) td{background:rgba(127,166,232,.035)}
code{color:var(--gold2);background:rgba(127,166,232,.10);padding:.05em .25em;border-radius:4px;font-size:.88em}
math{color:var(--cream);font-family:'Latin Modern Math','STIX Two Math','Cambria Math','Libertinus Math',serif;font-size:1.02em}
math[display=block]{overflow-x:auto;overflow-y:hidden;max-width:100%;margin:.9em 0;padding:.2em 0}
figure.plate{background:rgba(3,5,13,.66);border:1px solid var(--line);border-radius:16px;padding:16px 18px 14px;margin:1.6em 0}
figure.plate img{width:100%;max-width:1150px;display:block;margin:0 auto;cursor:zoom-in}
figcaption{color:var(--muted);font-size:.93em;line-height:1.45;margin-top:.6em}
.liveplate p{max-width:62em}
.clockwrap{display:grid;grid-template-columns:minmax(300px,760px) minmax(260px,1fr);gap:22px;align-items:start}
#explorer{width:100%;height:auto;aspect-ratio:1/1;border-radius:50%;background:radial-gradient(circle,#0b1430 0,#050913 70%);box-shadow:0 0 60px rgba(127,166,232,.12)}
.panel label{display:block;margin:0 0 10px;color:var(--gold2);font:600 1.05rem var(--display)}
.panel select,.panel input[type=number]{margin-left:8px;background:#0b1430;color:var(--cream);border:1px solid var(--gline);border-radius:8px;padding:4px 8px;font:inherit;font-size:.95rem;width:9em}
.panel input[type=range]{width:100%;accent-color:#e2bd6c;margin:2px 0 12px}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.btns button{background:linear-gradient(160deg,rgba(30,44,96,.9),rgba(5,8,20,.9));color:var(--gold2);border:1px solid var(--gline);border-radius:999px;padding:6px 14px;font:500 .95rem var(--serif);cursor:pointer}
.btns button:hover,.btns button.on{background:rgba(226,189,108,.2);color:var(--cream)}
table.ro{display:table;width:100%;font-size:.86em}
table.ro th{background:rgba(30,44,96,.55);width:55%}
.hint{font-size:.85em;color:var(--muted)}
.nowrap{white-space:nowrap}
#lightbox{position:fixed;inset:0;z-index:50;background:rgba(2,3,8,.92);display:none;align-items:center;justify-content:center;cursor:zoom-out;padding:3vw}
#lightbox img{max-width:96vw;max-height:92vh;border-radius:8px;box-shadow:0 0 80px rgba(0,0,0,.8)}
#status-bar{position:fixed;right:14px;bottom:12px;z-index:9;background:rgba(4,7,17,.92);border:1px solid var(--line);border-radius:999px;padding:7px 14px;color:var(--gold2);font:13px var(--serif);box-shadow:0 8px 22px rgba(0,0,0,.35);max-width:60vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#progress{position:fixed;left:0;top:0;height:3px;z-index:10;background:linear-gradient(90deg,#7fa6e8,#e2bd6c);width:0}
p.advisory{font:italic 500 .92rem/1.4 var(--display);letter-spacing:.06em;color:var(--muted);text-align:center;margin:6px 0 0}
@media(max-width:1050px){
 body{padding:14px 14px 60px;font-size:17px}
 nav#TOC{position:relative;float:none;width:auto;max-height:340px;margin:0 0 20px}
 body>p,body>section,body>div:not(.titlemeta):not(#lightbox):not(#status-bar){margin-left:0}
 section.level1{padding:16px 16px 22px}
 .clockwrap{grid-template-columns:1fr}
}
@media print{
 #bg,#status-bar,#progress,nav#TOC,.btns,#lightbox{display:none!important}
 body{max-width:none;padding:0 14mm;font-size:11pt}
 body>p,body>section,body>div{margin-left:0!important}
 section.level1{box-shadow:none;break-inside:auto}
 figure.plate{break-inside:avoid}
}
'''

JS = r'''
(function(){
const SINGER = __SINGER__;
const TAU = Math.PI*2;
function gcd(a,b){while(b){[a,b]=[b,a%b];}return a;}
function dil(S,u){const v=S.v;const a=S.D.map(d=>Number((BigInt(d)*BigInt(u))%BigInt(v)));a.sort((x,y)=>x-y);return a;}
function dilFast(D,u,v){const a=new Array(D.length);for(let i=0;i<D.length;i++)a[i]=(D[i]*u)%v;a.sort((x,y)=>x-y);return a;}
function gapsOf(a,v){const g=new Array(a.length);for(let i=0;i<a.length;i++){g[i]=(i+1<a.length?a[i+1]:a[0]+v)-a[i];}return g;}
function largest(a,v){let best=-1,bi=0;for(let i=0;i<a.length;i++){const g=(i+1<a.length?a[i+1]:a[0]+v)-a[i];if(g>best){best=g;bi=i;}}return [best,bi];}

/* ---------- background: slow star mesh ---------- */
const bg=document.getElementById('bg'),bx=bg.getContext('2d');let stars=[];
function bgsize(){bg.width=innerWidth*devicePixelRatio;bg.height=innerHeight*devicePixelRatio;stars=[];const n=Math.round(bg.width*bg.height/26000);for(let i=0;i<n;i++)stars.push([Math.random(),Math.random(),Math.random()]);}
addEventListener('resize',bgsize);bgsize();
function drawBg(t){const W=bg.width,H=bg.height;const g=bx.createRadialGradient(W*.62,H*.42,0,W*.62,H*.42,Math.max(W,H)*.8);
 g.addColorStop(0,'#0a1230');g.addColorStop(.55,'#050816');g.addColorStop(1,'#03050c');bx.fillStyle=g;bx.fillRect(0,0,W,H);
 const cx=W*.72,cy=H*.38,R=Math.min(W,H)*.9;bx.lineWidth=devicePixelRatio;
 for(let j=1;j<=7;j++){bx.strokeStyle=`rgba(127,166,232,${0.035+0.01*(j%2)})`;bx.beginPath();bx.ellipse(cx,cy,R*j/7,R*j/7*.42,-0.35+t*0.00002*j,0,TAU);bx.stroke();}
 for(const s of stars){const tw=.35+.65*Math.abs(Math.sin(t*0.0006+s[2]*40));bx.fillStyle=`rgba(${s[2]>.85?'226,189,108':'190,205,240'},${0.18*tw+0.05})`;bx.fillRect(s[0]*W,s[1]*H,devicePixelRatio*(s[2]>.9?1.6:1),devicePixelRatio*(s[2]>.9?1.6:1));}}

/* ---------- hero: the doubling clock (q = 64) ---------- */
const hc=document.getElementById('heroclock'),hx=hc.getContext('2d');
const H64=SINGER['64'];const v64=H64.v,D64=H64.D;
function hsize(){const r=hc.getBoundingClientRect();hc.width=r.width*devicePixelRatio;hc.height=r.height*devicePixelRatio;}
addEventListener('resize',hsize);hsize();
const PERIOD=14000;
function drawHero(t){
 const W=hc.width,H=hc.height;hx.clearRect(0,0,W,H);
 const cx=W*0.70,cy=H*0.52,R=Math.min(W*0.30,H*0.43);
 const ph=(t%PERIOD)/PERIOD; // 0..1
 const ease=ph<0.18?0:(ph>0.82?1:(ph-0.18)/0.64);
 const s=0.5-0.5*Math.cos(Math.PI*ease);
 const u=Math.pow(2,s); // continuous dilate from 1 to 2
 const settle=ph<0.18?1-ph/0.18:(ph>0.82?(ph-0.82)/0.18:0);
 // glow
 const gl=hx.createRadialGradient(cx,cy,0,cx,cy,R*1.5);gl.addColorStop(0,'rgba(226,189,108,0.13)');gl.addColorStop(0.45,'rgba(93,127,208,0.07)');gl.addColorStop(1,'rgba(3,5,12,0)');hx.fillStyle=gl;hx.fillRect(0,0,W,H);
 // gear rings with teeth
 hx.lineWidth=devicePixelRatio;
 for(let j=0;j<4;j++){const rr=R*(1.10+0.11*j);const rot=(t*0.00004*(j%2?-1:1)*(j+1));
  hx.strokeStyle=`rgba(127,166,232,${0.30-0.05*j})`;hx.beginPath();hx.arc(cx,cy,rr,0,TAU);hx.stroke();
  const teeth=[17,33,65,129][j];hx.strokeStyle=`rgba(226,189,108,${0.45-0.08*j})`;hx.beginPath();
  for(let i=0;i<teeth;i++){const a=rot+TAU*i/teeth;hx.moveTo(cx+Math.sin(a)*rr,cy-Math.cos(a)*rr);hx.lineTo(cx+Math.sin(a)*(rr+R*0.025),cy-Math.cos(a)*(rr+R*0.025));}hx.stroke();}
 // inner mesh ellipses (violet)
 for(let j=1;j<=5;j++){hx.strokeStyle=`rgba(157,134,240,${0.07})`;hx.beginPath();hx.ellipse(cx,cy,R*j/5,R*j/5*(0.35+0.13*Math.sin(t*0.0002+j)),t*0.00005*j,0,TAU);hx.stroke();}
 // marks at angle 2π u d / v
 const pts=D64.map(d=>{const a=TAU*((u*d)%v64)/v64;return [cx+Math.sin(a)*R,cy-Math.cos(a)*R,a];});
 // chords: every pair (each nonzero difference once when settled)
 const ca=0.06+0.07*settle;hx.strokeStyle=`rgba(127,166,232,${ca})`;hx.lineWidth=devicePixelRatio*0.7;hx.beginPath();
 for(let i=0;i<pts.length;i++)for(let k=i+1;k<pts.length;k++){hx.moveTo(pts[i][0],pts[i][1]);hx.lineTo(pts[k][0],pts[k][1]);}hx.stroke();
 // trails: each mark's path d·u, u in [1,u]
 hx.lineWidth=devicePixelRatio*1.1;
 for(let i=0;i<D64.length;i+=1){const d=D64[i];hx.strokeStyle='rgba(226,189,108,0.22)';hx.beginPath();
  const steps=24;for(let st=0;st<=steps;st++){const uu=Math.pow(2,s*st/steps);const a=TAU*((uu*d)%v64)/v64;const rr=R*(1-0.06*Math.sin(Math.PI*st/steps)*(1-settle));
   const x=cx+Math.sin(a)*rr,y=cy-Math.cos(a)*rr;if(st===0)hx.moveTo(x,y);else{ // avoid wrap jumps
    const pa=TAU*((Math.pow(2,s*(st-1)/steps)*d)%v64)/v64;if(Math.abs(a-pa)>Math.PI)hx.moveTo(x,y);else hx.lineTo(x,y);} }
  hx.stroke();}
 // record gap arc when settled (unit 1 set's largest gap, then same set at u=2)
 if(settle>0.01){const sorted=D64.slice().sort((a,b)=>a-b);const [G,bi]=largest(sorted,v64);const a0=TAU*sorted[bi]/v64,a1=a0+TAU*G/v64;
  hx.strokeStyle=`rgba(240,212,149,${0.85*settle})`;hx.lineWidth=devicePixelRatio*3.2;hx.beginPath();hx.arc(cx,cy,R*1.045,a0-Math.PI/2,a1-Math.PI/2);hx.stroke();}
 // beads
 for(const p of pts){const g2=hx.createRadialGradient(p[0],p[1],0,p[0],p[1],R*0.035);g2.addColorStop(0,'rgba(255,236,180,0.95)');g2.addColorStop(0.35,'rgba(226,189,108,0.55)');g2.addColorStop(1,'rgba(226,189,108,0)');
  hx.fillStyle=g2;hx.beginPath();hx.arc(p[0],p[1],R*0.035,0,TAU);hx.fill();}
 // inner dial: the record dilate (u = 221), turning slowly, its record gap in gold
 {const Ri=R*0.56,rot=t*0.00003;const rec=D64.map(d=>(d*221)%v64).sort((x,y)=>x-y);const [Gi,bii]=largest(rec,v64);
  hx.strokeStyle='rgba(127,166,232,0.28)';hx.lineWidth=devicePixelRatio;hx.beginPath();hx.arc(cx,cy,Ri,0,TAU);hx.stroke();
  const ip=rec.map(d=>{const a=rot+TAU*d/v64;return [cx+Math.sin(a)*Ri,cy-Math.cos(a)*Ri];});
  hx.strokeStyle='rgba(157,134,240,0.07)';hx.beginPath();for(let i=0;i<ip.length;i++)for(let k=i+1;k<ip.length;k+=3){hx.moveTo(ip[i][0],ip[i][1]);hx.lineTo(ip[k][0],ip[k][1]);}hx.stroke();
  const b0=rot+TAU*rec[bii]/v64,b1=b0+TAU*Gi/v64;hx.strokeStyle='rgba(240,212,149,0.8)';hx.lineWidth=devicePixelRatio*2.4;hx.beginPath();hx.arc(cx,cy,Ri*1.07,b0-Math.PI/2,b1-Math.PI/2);hx.stroke();
  hx.fillStyle='rgba(230,223,205,0.85)';for(const p of ip){hx.beginPath();hx.arc(p[0],p[1],devicePixelRatio*1.6,0,TAU);hx.fill();}
  hx.strokeStyle='rgba(243,234,216,0.7)';hx.lineWidth=devicePixelRatio;hx.beginPath();hx.moveTo(cx+Math.sin(rot)*Ri*0.9,cy-Math.cos(rot)*Ri*0.9);hx.lineTo(cx+Math.sin(rot)*Ri*1.12,cy-Math.cos(rot)*Ri*1.12);hx.stroke();
  // spokes linking the dials, like a gear train
  hx.strokeStyle='rgba(226,189,108,0.10)';hx.beginPath();for(let i=0;i<24;i++){const a=TAU*i/24-rot*2;hx.moveTo(cx+Math.sin(a)*Ri*1.15,cy-Math.cos(a)*Ri*1.15);hx.lineTo(cx+Math.sin(a)*R*0.95,cy-Math.cos(a)*R*0.95);}hx.stroke();}
 // residue 0 tick
 hx.strokeStyle='rgba(243,234,216,0.9)';hx.lineWidth=devicePixelRatio*1.6;hx.beginPath();hx.moveTo(cx,cy-R*0.97);hx.lineTo(cx,cy-R*1.09);hx.stroke();
 // dilate readout
 hx.fillStyle='rgba(240,212,149,0.75)';hx.font=`${Math.round(12*devicePixelRatio)}px 'EB Garamond',Georgia,serif`;hx.textAlign='center';
 hx.fillText(`u = ${u.toFixed(3)}`+(settle>0.5?(u>1.5?'   2D = D':'   D'):''),cx,cy+R*1.62>H-6?H-8*devicePixelRatio:cy+R*1.62);
}

/* ---------- explorer ---------- */
const ex=document.getElementById('explorer'),xx=ex.getContext('2d');
const qsel=document.getElementById('qsel'),uin=document.getElementById('uin'),usl=document.getElementById('uslide');
Object.keys(SINGER).forEach(q=>{const o=document.createElement('option');o.value=q;o.textContent=q;qsel.appendChild(o);});qsel.value='64';
let cur=null,units=[],uval=1,fly=null,play=null;
function setQ(q){const S=SINGER[q];units=[];for(let u=1;u<S.v;u++)if(gcd(u,S.v)===1)units.push(u);usl.max=units.length-1;cur={q:q,S:S,minU:null};setU(S.record_unit);}
function setU(u){u=Math.round(u);const S=cur.S;if(!(u>=1&&u<S.v)||gcd(u,S.v)!==1){document.getElementById('ro_u').textContent=`${u}: not a unit mod v`;return;}
 uval=u;uin.value=u;let lo=0,hi=units.length-1;while(lo<hi){const m=(lo+hi)>>1;if(units[m]<u)lo=m+1;else hi=m;}usl.value=lo;draw(u,null);}
function sidon(a,v){const seen=new Uint8Array(v);for(let i=0;i<a.length;i++)for(let j=0;j<a.length;j++){if(i===j)continue;const d=(a[j]-a[i]+v)%v;if(seen[d])return false;seen[d]=1;}return true;}
function draw(u,uc){const S=cur.S,v=S.v,k=S.D.length,r=S.r;const W=ex.width,cx=W/2,cy=W/2,R=W*0.40;
 xx.clearRect(0,0,W,W);
 const isFly=uc!==null&&uc!==undefined;const a=isFly?null:dil(S,u);
 const ang=d=>TAU*d/v;
 // rings
 xx.strokeStyle='rgba(127,166,232,0.35)';xx.lineWidth=1;xx.beginPath();xx.arc(cx,cy,R,0,TAU);xx.stroke();
 xx.strokeStyle='rgba(226,189,108,0.25)';xx.beginPath();for(let i=0;i<120;i++){const t=TAU*i/120;xx.moveTo(cx+Math.sin(t)*R*1.13,cy-Math.cos(t)*R*1.13);xx.lineTo(cx+Math.sin(t)*R*(i%10?1.15:1.18),cy-Math.cos(t)*R*(i%10?1.15:1.18));}xx.stroke();
 let P;
 if(isFly){P=S.D.map(d=>{const t=TAU*((uc*d)%v)/v;return [cx+Math.sin(t)*R,cy-Math.cos(t)*R];});}
 else{P=a.map(d=>[cx+Math.sin(ang(d))*R,cy-Math.cos(ang(d))*R]);}
 if(k<=129){xx.strokeStyle=`rgba(127,166,232,${k<=65?0.10:0.05})`;xx.lineWidth=0.7;xx.beginPath();for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){xx.moveTo(P[i][0],P[i][1]);xx.lineTo(P[j][0],P[j][1]);}xx.stroke();}
 if(!isFly){const [G,bi]=largest(a,v);const a0=ang(a[bi]),a1=a0+TAU*G/v;
  xx.strokeStyle='rgba(240,212,149,0.95)';xx.lineWidth=7;xx.beginPath();xx.arc(cx,cy,R*1.06,a0-Math.PI/2,a1-Math.PI/2);xx.stroke();
  const mid=(a0+a1)/2;xx.setLineDash([6,6]);xx.strokeStyle='rgba(239,138,122,0.85)';xx.lineWidth=2;xx.beginPath();xx.arc(cx,cy,R*0.93,mid-Math.PI*r/v-Math.PI/2,mid+Math.PI*r/v-Math.PI/2);xx.stroke();xx.setLineDash([]);
  xx.fillStyle='#f0d495';xx.font='600 22px "Cormorant Garamond",Georgia,serif';xx.textAlign='center';xx.fillText('G = '+G,cx+Math.sin(mid)*R*1.13,cy-Math.cos(mid)*R*1.13+7);
  const g=gapsOf(a,v);const z=(a[bi]+G>=v)&&(a[bi]!==0);
  const set=new Set(a);const dbl=a.every(d=>set.has((2*d)%v));
  document.getElementById('ro_v').textContent=v.toLocaleString();document.getElementById('ro_k').textContent=k;
  document.getElementById('ro_u').textContent=u;document.getElementById('ro_G').textContent=G.toLocaleString();
  document.getElementById('ro_r').textContent=r.toLocaleString();document.getElementById('ro_ratio').textContent=(G/r).toFixed(3);
  document.getElementById('ro_empty').textContent=Math.max(0,G-r).toLocaleString();
  document.getElementById('ro_zero').textContent=z?'yes':'no';
  document.getElementById('ro_small').textContent=`${g.filter(x=>x===1).length} and ${g.filter(x=>x===2).length}`;
  document.getElementById('ro_dbl').textContent=dbl?'yes':'no';
  document.getElementById('ro_sidon').textContent=sidon(a,v)?'yes':'NO';
  document.getElementById('ro_rec').textContent=`G = ${S.G.toLocaleString()} at u = ${S.record_unit}; least ${S.least_G.toLocaleString()}`+(cur.minU?` at u = ${cur.minU}`:'');}
 for(const p of P){const g2=xx.createRadialGradient(p[0],p[1],0,p[0],p[1],k<=65?9:6);g2.addColorStop(0,'rgba(255,236,180,1)');g2.addColorStop(0.4,'rgba(226,189,108,0.6)');g2.addColorStop(1,'rgba(226,189,108,0)');xx.fillStyle=g2;xx.beginPath();xx.arc(p[0],p[1],k<=65?9:6,0,TAU);xx.fill();}
 xx.strokeStyle='#f3ead8';xx.lineWidth=2.5;xx.beginPath();xx.moveTo(cx,cy-R*0.96);xx.lineTo(cx,cy-R*1.12);xx.stroke();
 xx.fillStyle='#b9b3a4';xx.font='16px "EB Garamond",Georgia,serif';xx.textAlign='center';xx.fillText('0',cx,cy-R*1.2);
 if(isFly){xx.fillStyle='#f0d495';xx.font='600 24px "Cormorant Garamond",Georgia,serif';xx.fillText('u = '+uval+' × '+uc.toFixed(3),cx,cy+8);xx.fillStyle='#b9b3a4';xx.font='16px "EB Garamond",Georgia,serif';xx.fillText(uc>1.995?'back on the same set: 2uD = uD':'the dilate turns from u to 2u',cx,cy+36);}
}
qsel.onchange=()=>setQ(qsel.value);
uin.onchange=()=>setU(+uin.value);
usl.oninput=()=>setU(units[+usl.value]);
document.getElementById('brec').onclick=()=>setU(cur.S.record_unit);
document.getElementById('bone').onclick=()=>setU(1);
document.getElementById('brand').onclick=()=>setU(units[Math.floor(Math.random()*units.length)]);
document.getElementById('bmin').onclick=()=>{const S=cur.S,v=S.v;let best=1e18,bu=1;for(const u of units){const a=dilFast(S.D,u,v);const [G]=largest(a,v);if(G<best){best=G;bu=u;}}cur.minU=bu;setU(bu);};
const bplay=document.getElementById('bplay');
bplay.onclick=()=>{if(play){clearInterval(play);play=null;bplay.classList.remove('on');return;}bplay.classList.add('on');play=setInterval(()=>{let i=(+usl.value+1)%units.length;setU(units[i]);},140);};
const bfly=document.getElementById('bfly');
bfly.onclick=()=>{if(fly){fly=null;bfly.classList.remove('on');setU(uval);return;}bfly.classList.add('on');const t0=performance.now();const base=dil(cur.S,uval);
 fly=function(t){const ph=((t-t0)%6000)/6000;const s=0.5-0.5*Math.cos(Math.PI*Math.min(1,ph/0.8));const S=cur.S;const save=S.D;S.D=base;draw(null,Math.pow(2,s));S.D=save;};};
setQ('64');

/* ---------- loop ---------- */
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let lastBg=-1e9,heroOn=true;new IntersectionObserver(e=>{heroOn=e[0].isIntersecting;}).observe(hc);
function loop(t){if(t-lastBg>120){drawBg(t);lastBg=t;}if(heroOn)drawHero(reduce?PERIOD*0.9:t);if(fly)fly(t);requestAnimationFrame(loop);}
requestAnimationFrame(loop);

/* ---------- lightbox, progress, current section ---------- */
const lb=document.getElementById('lightbox'),lbi=lb.querySelector('img');
document.querySelectorAll('figure.plate img').forEach(im=>im.addEventListener('click',()=>{lbi.src=im.src;lb.style.display='flex';}));
lb.addEventListener('click',()=>lb.style.display='none');
const prog=document.getElementById('progress'),sb=document.getElementById('status-bar');
const heads=[...document.querySelectorAll('section.level1>h1, section.level2>h2')];
const tocA=[...document.querySelectorAll('nav#TOC a')];
addEventListener('scroll',()=>{const h=document.documentElement;prog.style.width=(100*h.scrollTop/(h.scrollHeight-h.clientHeight))+'%';
 let curH=null;for(const e of heads){if(e.getBoundingClientRect().top<120)curH=e;else break;}
 sb.textContent=curH?curH.textContent.replace(/\s+/g,' ').trim():'Erdős 30 — What the Ruler Must Keep';
 const id=curH?curH.parentElement.id:'';tocA.forEach(a=>a.classList.toggle('here',a.getAttribute('href')==='#'+id));},{passive:true});
})();
'''.replace("__SINGER__", json.dumps(SINGER))

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="author" content="Jeromie Beasley">
<title>Erdős Problem 30: What the Ruler Must Keep — version 5</title>
<style>
{FONTS}
{CSS}
</style>
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>
<div id="progress"></div>
{hero}
<p class="advisory">Reviewer advisory: this paper was created with AI assistance and has not been refereed.</p>
{toc}
{clock_section}
{body}
<div id="lightbox"><img alt=""></div>
<div id="status-bar">Erdős 30 — What the Ruler Must Keep</div>
<script>
{JS}
</script>
</body>
</html>'''
OUTF.write_text(page)
print("wrote", OUTF, round(len(page) / 1e6, 2), "MB")
left = re.findall(r'data-reference="([^"]*)">(\[[^<]*\])</a>', page)
print("unresolved refs:", left)
