"""高1 数学A 内分・外分の練習（12/1 火の追加。⑥ 三角形と比 のつづき）。
A4 縦・2ページ。その1＝数直線に内分点・外分点をしるす（4本）／その2＝内分点・外分点の長さを求める（8問）。
問題 pdf/k1_naibun_gaibun_1.pdf と、赤で答え・途中式を書きこんだ pdf/k1_naibun_gaibun_1_ans.pdf。
  cd tools && python3 k1_naibun_gaibun_1.py      （点の位置・長さは Fraction で確かめる）
"""
import re
from fractions import Fraction as Fr
from pathlib import Path
from playwright.sync_api import sync_playwright
from texlib import tex, doc as texdoc

OUT = Path(__file__).resolve().parent.parent / "pdf"
NAME = "k1_naibun_gaibun_1"

def naibun(ab, m, n): return Fr(ab*m, m+n)                 # A からの位置
def gaibun(ab, m, n): return Fr(ab*m, m-n)                 # A からの位置（m<n なら負＝A の外側）

# その1：数直線（A=0, B=ab）。(内分 m:n, 外分 m:n, 外分 m:n)
LINES = [
    (5, (3, 2), (6, 1), (1, 2)),
    (6, (1, 2), (5, 2), (2, 5)),
    (4, (3, 1), (3, 1), (1, 3)),
    (8, (1, 1), (3, 1), (1, 5)),
]
X0, X1 = -6, 12

def frac_tex(a, b): return rf"\tfrac{{{a}}}{{{b}}}"

def line_items():
    out = []
    for ab, pi, qe, re_ in LINES:
        p, q, r = naibun(ab, *pi), gaibun(ab, *qe), gaibun(ab, *re_)
        for v in (p, q, r): assert v.denominator == 1 and X0 <= v <= X1, (ab, v)
        sols = [rf"P：内分<br>$\mathrm{{AP}}={ab}\times{frac_tex(pi[0], pi[0]+pi[1])}={int(p)}$ 目もり",
                rf"Q：${qe[0]}>{qe[1]}$ → B の外側<br>$\mathrm{{AQ}}={ab}\times{frac_tex(qe[0], qe[0]-qe[1])}={int(q)}$ 目もり",
                rf"R：${re_[0]}<{re_[1]}$ → A の外側<br>$\mathrm{{AR}}={ab}\times{frac_tex(re_[0], re_[1]-re_[0])}={int(-r)}$ 目もり"]
        q_txt = (rf"線分 AB を ${pi[0]}:{pi[1]}$ に内分する点 P，${qe[0]}:{qe[1]}$ に外分する点 Q，"
                 rf"${re_[0]}:{re_[1]}$ に外分する点 R を，下の図にしるせ。")
        out.append((q_txt, ab, {"P": int(p), "Q": int(q), "R": int(r)}, sols))
    return out

def numberline(ab, pts, ans):
    s = 30; W = (X1-X0)*s + 40; y = 34; X = lambda v: 20 + (v-X0)*s
    el = [f'<line x1="{X(X0)-10}" y1="{y}" x2="{X(X1)+10}" y2="{y}" stroke="#000" stroke-width="1.5"/>']
    el += [f'<line x1="{X(v)}" y1="{y-6}" x2="{X(v)}" y2="{y+6}" stroke="#000" stroke-width="1.2"/>' for v in range(X0, X1+1)]
    for v, n in ((0, "A"), (ab, "B")):
        el.append(f'<circle cx="{X(v)}" cy="{y}" r="3" fill="#000"/><text x="{X(v)}" y="{y+26}" font-size="16" text-anchor="middle" font-family="KaTeX_Main, serif">{n}</text>')
    if ans:
        for n, v in pts.items():
            el.append(f'<circle cx="{X(v)}" cy="{y}" r="4.5" fill="#d40000"/><text x="{X(v)}" y="{y-13}" font-size="16" text-anchor="middle" fill="#d40000" font-family="KaTeX_Main, serif">{n}</text>')
    return f'<svg viewBox="0 0 {W} 66" style="width:100%;height:auto" xmlns="http://www.w3.org/2000/svg">' + "".join(el) + '</svg>'

# その2：長さ。(問題文, 答え, 途中式, 検算)
def length_items():
    L = []
    L.append((r"$\mathrm{AB}=12$ の線分 AB を $1:3$ に内分する点を P とする。AP の長さ",
              r"\mathrm{AP}=3", [r"$\mathrm{AP}=12\times\dfrac{1}{1+3}$"], naibun(12, 1, 3) == 3))
    L.append((r"$\mathrm{AB}=12$ の線分 AB を $1:3$ に内分する点を P とする。PB の長さ",
              r"\mathrm{PB}=9", [r"$\mathrm{PB}=12\times\dfrac{3}{1+3}$"], 12 - naibun(12, 1, 3) == 9))
    L.append((r"$\mathrm{AB}=15$ の線分 AB を $2:3$ に内分する点を P とする。AP の長さ",
              r"\mathrm{AP}=6", [r"$\mathrm{AP}=15\times\dfrac{2}{2+3}$"], naibun(15, 2, 3) == 6))
    L.append((r"$\mathrm{AB}=8$ の線分 AB を $5:1$ に外分する点を Q とする。AQ の長さ",
              r"\mathrm{AQ}=10", [r"$5>1$ だから Q は B の外側", r"AB は差の $5-1=4$ つ分", r"$\mathrm{AQ}=8\times\dfrac{5}{4}$"], gaibun(8, 5, 1) == 10))
    L.append((r"$\mathrm{AB}=8$ の線分 AB を $5:1$ に外分する点を Q とする。BQ の長さ",
              r"\mathrm{BQ}=2", [r"AB は $4$ つ分だから $1$ つ分は $2$", r"$\mathrm{BQ}=2\times 1$"], gaibun(8, 5, 1) - 8 == 2))
    L.append((r"$\mathrm{AB}=9$ の線分 AB を $2:5$ に外分する点を R とする。AR の長さ",
              r"\mathrm{AR}=6", [r"$2<5$ だから R は A の外側", r"AB は差の $5-2=3$ つ分", r"$\mathrm{AR}=9\times\dfrac{2}{3}$"], -gaibun(9, 2, 5) == 6))
    L.append((r"$\mathrm{AB}=10$ の線分 AB を $4:3$ に外分する点を Q とする。AQ の長さ",
              r"\mathrm{AQ}=40", [r"$4>3$ だから Q は B の外側", r"AB は差の $1$ つ分", r"$\mathrm{AQ}=10\times\dfrac{4}{1}$"], gaibun(10, 4, 3) == 40))
    L.append((r"$\mathrm{AB}=6$ の線分 AB を $2:1$ に内分する点を P，$2:1$ に外分する点を Q とする。PQ の長さ",
              r"\mathrm{PQ}=8", [r"$\mathrm{AP}=6\times\dfrac{2}{3}=4$", r"$\mathrm{AQ}=6\times\dfrac{2}{1}=12$", r"$\mathrm{PQ}=12-4$"], gaibun(6, 2, 1) - naibun(6, 2, 1) == 8))
    for q, *_, chk in L: assert chk, q
    return L

CSS = r"""
@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;font-family:'Noto Sans CJK JP';font-size:11pt;line-height:1.45;color:#000;-webkit-print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:10mm 11mm 8mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.hd{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1.5pt solid #000;padding-bottom:1.5mm}
.hd .t{font-size:12.5pt;font-weight:600;white-space:nowrap}.hd .n{font-size:10.5pt;white-space:nowrap}.nw{white-space:nowrap}
.pt{border:1pt solid #666;border-radius:2mm;background:#f2f2f2;padding:2mm 3mm;margin:3mm 0 2mm;font-size:10pt;line-height:1.7}
.pt b{font-weight:600}.pt .lb{font-weight:600;margin-right:2mm}
.list{flex:1;display:flex;flex-direction:column;border-top:.8pt solid #000;min-height:0}
.item{flex:1 1 0;border-bottom:.8pt solid #000;padding:2.5mm 2mm;display:flex;flex-direction:column;min-height:0}
.grid{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);border-top:.8pt solid #000;border-left:.8pt solid #000;min-height:0}
.cell{border-right:.8pt solid #000;border-bottom:.8pt solid #000;padding:2mm 3mm;display:flex;flex-direction:column;min-height:0}
.q{font-size:11pt}.q .no{font-weight:600;margin-right:2mm}
.nl{margin:2mm 4mm 0}
.sol{color:#d40000;font-size:10.5pt;margin-top:1.5mm;line-height:1.85}.cell .sol>div{margin:1.2mm 0}.item .sol{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0 3mm;font-size:10pt;line-height:1.5}.sol .katex,.ans .v .katex{color:#d40000}
.ans{margin-top:auto;align-self:flex-end;white-space:nowrap;font-size:11pt}
.ans .v{display:inline-block;min-width:32mm;border-bottom:1pt solid #000;text-align:center;padding:0 1mm;color:#d40000}
.foot{text-align:center;font-size:9pt;margin-top:1.5mm}
"""
POINT = (r"$m:n$ に<b>内分</b>する点 P：A と B の<b>間</b>。<span class=nw>$\mathrm{AP}=\mathrm{AB}\times\dfrac{m}{m+n}$</span>（AB を「和」で分ける）<br>"
         r"$m:n$ に<b>外分</b>する点 Q：線分の<b>外</b>。$m>n$ なら B の外側，$m<n$ なら A の外側。"
         r"<span class=nw>$\mathrm{AQ}:\mathrm{QB}=m:n$</span> で，AB は「<b>差</b>」の分")
ANS = False
def sol(lines): return ('<div class="sol">' + "".join(f"<div>{l}</div>" for l in lines) + '</div>') if ANS else ''
def head(i, title):
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return f'<div class="hd"><div class="t">数学A 図形の性質　内分と外分の練習　{title}</div><div class="n">{nm}</div></div>'
def pages():
    items = "".join(f'<div class="item"><div class="q"><span class="no">({k+1})</span>{q}</div><div class="nl">{numberline(ab, pts, ANS)}</div>{sol(s)}</div>'
                    for k, (q, ab, pts, s) in enumerate(line_items()))
    p1 = (f'<div class="page">{head(0, "その1　数直線にしるす")}<div class="pt"><span class="lb">ポイント</span>{POINT}</div>'
          f'<div class="list">{items}</div><div class="foot">-1-</div></div>')
    cells = "".join(f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{q}を求めよ。</div>{sol(s)}'
                    f'<div class="ans">答　<span class="v">{"$"+a+"$" if ANS else ""}</span></div></div>'
                    for k, (q, a, s, _) in enumerate(length_items()))
    p2 = (f'<div class="page">{head(1, "その2　長さを求める")}<div class="pt"><span class="lb">ポイント</span>{POINT}<br>'
          f'まよったら，線分 AB と点の位置を<b>図にかいて</b>から考えよう。</div><div class="grid">{cells}</div><div class="foot">-2-</div></div>')
    return p1 + p2

def doc(): return texdoc(CSS, re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), pages()))

if __name__ == "__main__":
    bad = 0
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page()
        for ans, name in [(False, NAME), (True, NAME + "_ans")]:
            ANS = ans
            pg.set_content(doc()); pg.wait_for_timeout(300); pg.evaluate("document.fonts.ready")
            over = pg.evaluate("""()=>[...document.querySelectorAll('.item,.cell,.page')].filter(e=>e.scrollHeight>e.clientHeight+1).map(e=>e.textContent.slice(0,25))""")
            if over: bad += 1; print("!! はみ出し", name, over)
            pg.pdf(path=str(OUT / f"{name}.pdf"), prefer_css_page_size=True, print_background=True)
            print(name + ".pdf")
        br.close()
    if bad: raise SystemExit("はみ出しあり")
    print("検算OK：数直線", len(LINES), "本・長さ 8 問")
