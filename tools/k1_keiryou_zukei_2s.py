"""高1 三角比・図形の性質の復習（問題数を減らした版）。12/25 先生の希望「最初の復習プリントの問題数を減らすだけでいい」。
k1_keiryou_zukei_2（24問）から12問をそのまま選び、書くところを広くした。A4 縦・4ページ：その1・その2＝4問ずつ、その3・その4＝図つき2問ずつ。
問題・検算・図は k1_keiryou_zukei_2 のものを使う。選ぶ問題は KEEP（0から数えた番号）。
  cd tools && python3 k1_keiryou_zukei_2s.py
"""
import io
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
import k1_keiryou_zukei_2 as B
from k1_keiryou_zukei_2 import M, G, E, Z

NAME = "k1_keiryou_zukei_2s"
KEEP = [(0, 1, 2, 5), (1, 2, 3, 5), (2, 3), (1, 3)]
POINT3 = (r"<b>チェバ</b>：3本の線が1点で交わる。　<b>メネラウス</b>：1本の直線が横切る。<br>"
          r"どちらも　<span class=nw>$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$</span>（頂点 → 分点 → 頂点 → … と1周）")
POINT4 = (r"<b>円周角</b>：同じ弧に対する円周角は等しい。<b>円に内接する四角形</b>：向かい合う角の和は $180^\circ$<br>"
          r"<b>接線の長さ</b>：円の外の点から引いた2本の接線の長さは等しい（内接円でも使う）。")
pick = lambda xs, k: [xs[i] for i in k]
TEXT = [dict(Pg, qs=pick(Pg["qs"], k)) for Pg, k in zip(B.TEXT_PAGES, KEEP)]
CSS_T = G.CSS.replace("repeat(4,1fr)", "repeat(2,1fr)") + ".sol{font-size:11.5pt}.sol>div{margin:2.5mm 0}"
CSS_F = E.CSS + ".grid{grid-template-columns:1fr!important;grid-template-rows:repeat(2,minmax(0,1fr))!important}.fig svg{zoom:1.1}.sol{font-size:11.5pt}.sol>div{margin:1.6mm 0}"

if __name__ == "__main__":
    for Pg in TEXT:
        for q in Pg["qs"]: assert q[3](), q[0]
    bad = 0
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page()
        for ans, name in [(False, NAME), (True, NAME + "_ans")]:
            E.ANS = ans; Z.CHK.clear()
            p3, p4 = B.page3(), B.page4()
            p3 = dict(p3, items=pick(p3["items"], KEEP[2]), point=POINT3); p4 = dict(p4, items=pick(p4["items"], KEEP[3]), point=POINT4)
            b1, o1 = M.render(pg, CSS_T, "".join(M.text_page(i, Pg) for i, Pg in enumerate(TEXT)))
            b2, o2 = M.render(pg, CSS_F, M.fig_page(2, p3) + M.fig_page(3, p4))
            if o1 or o2: bad += 1; print("!! はみ出し", name, o1, o2)
            w = PdfWriter()
            for b in (b1, b2):
                for p in PdfReader(io.BytesIO(b)).pages: w.add_page(p)
            assert len(w.pages) == 4, len(w.pages)
            with open(Z.OUT / f"{name}.pdf", "wb") as fp: w.write(fp)
            print(name + ".pdf", "検算（図）", len(Z.CHK), "件OK")
        br.close()
    if bad: raise SystemExit("はみ出しあり")
