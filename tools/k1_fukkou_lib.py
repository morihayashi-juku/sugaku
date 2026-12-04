"""福高過去問の共通部品（A3・左右2列）。生徒の名前・書きこみは入れない。こたえは赤で書きこみ。"""
import re
from playwright.sync_api import sync_playwright
from texlib import tex, doc as texdoc
from k1_keiryou_teiki_34 import CSS, OUT

EXTRA = r"""
.free{flex:1 1 0;min-height:0;position:relative;margin-left:2mm}
.free.bx{border:1pt solid #000;margin-bottom:2mm}
.work{padding:1mm 3mm;font-size:12.5pt;line-height:1.65}
table.ans{margin-top:1mm}table.ans td{height:11.5mm}
.row3{display:flex;justify-content:space-between;margin:1mm 4mm}.row2{display:grid;grid-template-columns:1fr 1fr;margin:1mm 4mm;row-gap:2mm}
p{margin:1mm 0 1mm 8mm}
.bl{display:inline-block;border:1pt solid #000;min-width:18mm;height:8mm;line-height:7mm;text-align:center;vertical-align:middle;padding:0 2mm}
"""

class Sheet:
    ans = False
    def red(s, x): return f'<span class="red">{x}</span>' if s.ans else ''
    def blank(s, v, w=18): return f'<span class="bl" style="min-width:{w}mm">{s.red(v)}</span>'
    def big(s, n, txt, pt=""):
        return f'<div class="big"><span class="no">{n}</span><span>{txt}</span>' + (f'<span class="pt">&lt;{pt}&gt;</span>' if pt else '') + '</div>'
    def sub(s, t): return f'<div class="sub">{t}</div>'
    def free(s, lines=(), grow=1, box=False):
        body = '<div class="work red">' + "".join(f"<div>{l}</div>" for l in lines) + '</div>' if s.ans else ''
        return f'<div class="free{" bx" if box else ""}" style="flex-grow:{grow}">{body}</div>'
    def q(s, t, lines, grow=1, box=False): return s.sub(t) + s.free(lines, grow, box)
    def table(s, rows):
        """rows: [(大問の小番号, [(見出し, 答え), ...]), ...]"""
        out = ''
        for g, cells in rows:
            inner = "".join(f'<td style="width:9mm">{h}</td><td>{s.red(v)}</td>' for h, v in cells)
            out += f'<table class="ans" style="margin-top:-1pt;table-layout:fixed"><tr><td style="width:11mm">{g}</td>{inner}</tr></table>'
        return f'<div style="margin-bottom:2mm">{out}</div>'

def build(name, title, pages):
    """pages(sheet) -> [(左の列, 右の列), ...]"""
    s = Sheet()
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page()
        for s.ans, fn in [(False, name), (True, name + "_ans")]:
            body = ""
            for n, (l, r) in enumerate(pages(s), 1):
                t = f"福高過去問　{title}　No.{n}" + ('　<span class="red">【解答】</span>' if s.ans else '')
                body += f'<div class="page"><div class="hd"><div class="t" style="font-size:13.5pt">{t}</div><div class="n">(　)組(　)番 名前(　　　　　　)</div></div><div class="cols"><div class="col l">{l}</div><div class="col r">{r}</div></div><div class="foot">-{n}-</div></div>'
            html = texdoc(CSS + EXTRA, re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), body))
            pg.set_content(html); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
            over = pg.evaluate("()=>[...document.querySelectorAll('.col,.free')].map((e,i)=>[i,e.scrollHeight-e.clientHeight]).filter(a=>a[1]>2)")
            if over: print("!! はみ出し", fn, over)
            pg.pdf(path=str(OUT / f"{fn}.pdf"), prefer_css_page_size=True, print_background=True)
            print(fn)
        br.close()
