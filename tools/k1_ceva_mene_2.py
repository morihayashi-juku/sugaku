"""高1 数学A 図形の性質「チェバの定理・メネラウスの定理」練習2。12/15（火）の授業（12/11 先生の依頼「チェバ・メネラウスの問題もお願いします」）。
A4 縦・4ページ（その1〜その4・各4問）。k1_ceva_mene_1（12/11）と数・形を変えた問題。図は座標から描き、比・長さは座標で確かめる。
問題 pdf/k1_ceva_mene_2.pdf と、赤で答え・途中式を書きこんだ pdf/k1_ceva_mene_2_ans.pdf。
  cd tools && python3 k1_ceva_mene_2.py
その1 チェバの定理／その2 メネラウスの定理／その3 中の線分の比（チェバ＋メネラウス）／その4 まとめ（どちらの定理を使うか）
"""
import re
from playwright.sync_api import sync_playwright
import k1_zukei_teiki_1 as Z
import k1_en_seishitsu_1 as E
from k1_zukei_teiki_1 import P, add, lerp, dist, ok
from k1_en_seishitsu_1 import F
from k1_sankaku_shin_1 import names
from k1_ceva_mene_1 import TRI, wsum, ratio, ceva, ceva_fig, mene, mene_fig, lab_up
from texlib import tex, doc as texdoc

NAME = "k1_ceva_mene_2"
CEVA = r"チェバの定理より $\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$"
MENE = r"メネラウスの定理より $\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$"

# ---------- その1 チェバの定理 ----------
def page1():
    it = []
    pts = ceva(3, 1, 2); A, B, C, O, Pp, Q, R = pts
    ok("1-1a", ratio(A, R, B), 2/6); ok("1-1b", ratio(B, Pp, C), 4/2); ok("1-1", ratio(C, Q, A), 6/4)
    f = ceva_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "6"); f.lab(B, Pp, "4"); f.lab(Pp, C, "2"); f.lab(C, Q, "x"); f.lab(Q, A, "4")
    it.append((f.svg(), [CEVA, r"$\dfrac{2}{6}\cdot\dfrac{4}{2}\cdot\dfrac{x}{4}=1$", r"$\dfrac{x}{6}=1$"], r"x=6"))
    pts = ceva(4, 6, 3); A, B, C, O, Pp, Q, R = pts
    ok("1-2a", ratio(A, R, B), 3/2); ok("1-2b", ratio(B, Pp, C), 1/2); ok("1-2", ratio(A, Q, C), 3/4)
    f = ceva_fig(pts)
    it.append((f.svg(), [r"$\dfrac{3}{2}\cdot\dfrac{1}{2}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$", r"$\dfrac{\mathrm{CQ}}{\mathrm{QA}}=\dfrac{4}{3}$"],
               r"\mathrm{AQ}:\mathrm{QC}=3:4", r"$\mathrm{AR}:\mathrm{RB}=3:2$，$\mathrm{BP}:\mathrm{PC}=1:2$ のとき，$\mathrm{AQ}:\mathrm{QC}$"))
    pts = ceva(10, 3, 5); A, B, C, O, Pp, Q, R = pts
    ok("1-3a", ratio(B, Pp, C), 5/3); ok("1-3b", ratio(C, Q, A), 4/2); ok("1-3", ratio(A, R, B), 3/10)
    f = ceva_fig(pts); f.lab(A, R, "3"); f.lab(R, B, "x"); f.lab(B, Pp, "5"); f.lab(Pp, C, "3"); f.lab(C, Q, "4"); f.lab(Q, A, "2")
    it.append((f.svg(), [r"$\dfrac{3}{x}\cdot\dfrac{5}{3}\cdot\dfrac{4}{2}=1$", r"$\dfrac{10}{x}=1$"], r"x=10"))
    pts = ceva(1, 1, 3); A, B, C, O, Pp, Q, R = pts
    ok("1-4a", ratio(A, R, B), 1); ok("1-4b", ratio(C, Q, A), 1/3); ok("1-4", ratio(B, Pp, C), 3)
    f = ceva_fig(pts)
    it.append((f.svg(), [r"$\dfrac{1}{1}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{1}{3}=1$", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}=3$"],
               r"\mathrm{BP}:\mathrm{PC}=3:1", r"R は AB の中点，$\mathrm{CQ}:\mathrm{QA}=1:3$ のとき，$\mathrm{BP}:\mathrm{PC}$"))
    return dict(title="その1　チェバの定理",
        point=r"3本の線が1点 O で交わるとき　<span class=nw>$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$</span><br>"
              r"A から出発して，<b>頂点 → 分点 → 頂点 → …</b> と三角形を1周して A にもどる。",
        lead="次の図で，AP，BQ，CR は1点 O で交わっている。$x$ や比を求めよ。", items=it)

# ---------- その2 メネラウスの定理 ----------
def page2():
    it = []
    pts = mene(1, 2, 3, 2); A, B, C, Pp, Q, R = pts
    ok("2-1", dist(C, Pp)/dist(B, C)*4, 2)
    f = mene_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "4"); f.lab(A, Q, "3"); f.lab(Q, C, "2"); f.lab(B, C, "4"); lab_up(f, C, Pp, "x")
    it.append((f.svg(), [MENE, r"$\dfrac{2}{4}\cdot\dfrac{4+x}{x}\cdot\dfrac{2}{3}=1$", r"$4+x=3x$"], r"x=2"))
    pts = mene(2, 1, 4, 1); A, B, C, Pp, Q, R = pts
    ok("2-2a", dist(B, C), dist(C, Pp)); ok("2-2", ratio(A, R, B), 2)
    f = mene_fig(pts)
    it.append((f.svg(), [r"$\mathrm{BC}=\mathrm{CP}$ より $\mathrm{BP}:\mathrm{PC}=2:1$", r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{2}{1}\cdot\dfrac{1}{4}=1$",
                          r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}=2$"], r"\mathrm{AR}:\mathrm{RB}=2:1",
               r"$\mathrm{BC}=\mathrm{CP}$，$\mathrm{AQ}:\mathrm{QC}=4:1$ のとき，$\mathrm{AR}:\mathrm{RB}$"))
    pts = mene(1, 2, 2, 1); A, B, C, Pp, Q, R = pts
    ok("2-3", dist(C, Pp)/dist(B, C)*9, 3)
    f = mene_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "4"); f.lab(A, Q, "4"); f.lab(Q, C, "2"); f.lab(B, C, "9"); lab_up(f, C, Pp, "x")
    it.append((f.svg(), [r"$\dfrac{2}{4}\cdot\dfrac{9+x}{x}\cdot\dfrac{2}{4}=1$", r"$9+x=4x$"], r"x=3"))
    pts = mene(3, 1, 9, 1); A, B, C, Pp, Q, R = pts
    ok("2-4a", dist(C, Pp)/dist(B, C)*6, 3); ok("2-4", ratio(A, Q, C), 9)
    f = mene_fig(pts); f.lab(A, R, "3"); f.lab(R, B, "1"); f.lab(B, C, "6"); lab_up(f, C, Pp, "3")
    it.append((f.svg(), [r"$\mathrm{BP}=6+3=9$", r"$\dfrac{3}{1}\cdot\dfrac{9}{3}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$", r"$\dfrac{\mathrm{CQ}}{\mathrm{QA}}=\dfrac{1}{9}$"],
               r"\mathrm{AQ}:\mathrm{QC}=9:1", r"$\mathrm{AQ}:\mathrm{QC}$"))
    return dict(title="その2　メネラウスの定理",
        point=r"直線が三角形の辺（またはその延長）と R，P，Q で交わるとき　<span class=nw>$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$</span><br>"
              r"P は BC の<b>延長上</b>。BP は「B から P まで」なので $\mathrm{BC}+\mathrm{CP}$。",
        lead="次の図で，直線 PR は AB，AC，BC の延長とそれぞれ R，Q，P で交わっている。$x$ や比を求めよ。", items=it)

# ---------- その3 中の線分の比 ----------
def inter(p1, p2, p3, p4):
    d = (p1[0]-p2[0])*(p3[1]-p4[1]) - (p1[1]-p2[1])*(p3[0]-p4[0])
    s = ((p1[0]-p3[0])*(p3[1]-p4[1]) - (p1[1]-p3[1])*(p3[0]-p4[0])) / d
    return lerp(p1, p2, s)

def page3():
    it = []
    pts = ceva(2, 4, 1); A, B, C, O, Pp, Q, R = pts
    ok("3-1", ratio(B, Pp, C), 1/4); ok("3-2", ratio(A, O, Pp), 5/2)
    def fig():
        f = F(33); f.poly(A, B, C); f.seg(B, Q, 1.2); f.seg(C, R, 1.2); f.seg(A, Pp, 1.2, dash=True); f.dot(O, r=2)
        for p in (Pp, Q, R): f.dot(p, r=2)
        names(f, A, B, C); f.name(Pp, "P", (0, -1)); f.name(Q, "Q", (1, .5)); f.name(R, "R", (-1, .5)); f.text(add(O, (11/f.s, 9/f.s)), "O", 13)
        return f
    q = r"$\mathrm{AR}:\mathrm{RB}=2:1$，$\mathrm{AQ}:\mathrm{QC}=1:2$。BQ と CR の交点を O，AO と BC の交点を P とする。"
    it.append((fig().svg(), [r"チェバの定理より $\dfrac{2}{1}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{2}{1}=1$", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}=\dfrac{1}{4}$"],
               r"\mathrm{BP}:\mathrm{PC}=1:4", q + r"$\mathrm{BP}:\mathrm{PC}$ を求めよ。"))
    it.append((fig().svg(), [r"△ABP と直線 RC でメネラウスの定理", r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BC}}{\mathrm{CP}}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$",
                             r"$\dfrac{2}{1}\cdot\dfrac{5}{4}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$ より $\dfrac{\mathrm{PO}}{\mathrm{OA}}=\dfrac{2}{5}$"],
               r"\mathrm{AO}:\mathrm{OP}=5:2", q + r"(1) を使って $\mathrm{AO}:\mathrm{OP}$ を求めよ。"))
    A, B, C = TRI; Pp = lerp(B, C, 2/3); Q = lerp(A, C, .5); O = inter(A, Pp, B, Q)
    ok("3-3", ratio(A, O, Pp), 3/2); ok("3-4", ratio(B, O, Q), 4)
    def fig2():
        f = F(33); f.poly(A, B, C); f.seg(A, Pp, 1.2); f.seg(B, Q, 1.2); f.dot(O, r=2); f.dot(Pp, r=2); f.dot(Q, r=2)
        names(f, A, B, C); f.name(Pp, "P", (0, -1)); f.name(Q, "Q", (1, .5)); f.text(add(O, (-4/f.s, 15/f.s)), "O", 13)
        from k1_sankaku_shin_1 import tick
        tick(f, A, Q); tick(f, Q, C)
        return f
    q = r"$\mathrm{BP}:\mathrm{PC}=2:1$，Q は AC の中点。AP と BQ の交点を O とする。"
    it.append((fig2().svg(), [r"△APC と直線 BQ でメネラウスの定理", r"$\dfrac{\mathrm{AO}}{\mathrm{OP}}\cdot\dfrac{\mathrm{PB}}{\mathrm{BC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$",
                              r"$\dfrac{\mathrm{AO}}{\mathrm{OP}}\cdot\dfrac{2}{3}\cdot\dfrac{1}{1}=1$ より $\dfrac{\mathrm{AO}}{\mathrm{OP}}=\dfrac{3}{2}$"],
               r"\mathrm{AO}:\mathrm{OP}=3:2", q + r"$\mathrm{AO}:\mathrm{OP}$ を求めよ。"))
    it.append((fig2().svg(), [r"△BCQ と直線 AP でメネラウスの定理", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CA}}{\mathrm{AQ}}\cdot\dfrac{\mathrm{QO}}{\mathrm{OB}}=1$",
                              r"$\dfrac{2}{1}\cdot\dfrac{2}{1}\cdot\dfrac{\mathrm{QO}}{\mathrm{OB}}=1$ より $\dfrac{\mathrm{QO}}{\mathrm{OB}}=\dfrac{1}{4}$"],
               r"\mathrm{BO}:\mathrm{OQ}=4:1", q + r"$\mathrm{BO}:\mathrm{OQ}$ を求めよ。"))
    return dict(title="その3　中の線分の比を求める",
        point=r"AO:OP のような<b>中の線分の比</b>は，その線分をふくむ<b>三角形</b>（△ABP や △APC）と，それを<b>横切る直線</b>を見つけてメネラウス。<br>"
              r"三角形の頂点から出発し，<b>直線との交点 → 頂点 → 交点 → …</b> と1周する。",
        lead="次の問いに答えよ。", items=it)

# ---------- その4 まとめ ----------
def page4():
    it = []
    pts = ceva(2, 1, 1); A, B, C, O, Pp, Q, R = pts
    ok("4-1a", ratio(A, R, B), 2/4); ok("4-1b", ratio(C, Q, A), 4/2); ok("4-1", dist(B, Pp)/dist(Pp, C)*3, 3)
    f = ceva_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "4"); f.lab(B, Pp, "x"); f.lab(Pp, C, "3"); f.lab(C, Q, "4"); f.lab(Q, A, "2")
    it.append((f.svg(), [r"3本の線が1点で交わる → チェバ", r"$\dfrac{2}{4}\cdot\dfrac{x}{3}\cdot\dfrac{4}{2}=1$", r"$\dfrac{x}{3}=1$"], r"x=3",
               r"AP，BQ，CR は1点 O で交わる。"))
    pts = mene(3, 6, 5, 5); A, B, C, Pp, Q, R = pts
    ok("4-2", dist(C, Pp)/dist(B, C)*4, 4)
    f = mene_fig(pts); f.lab(A, R, "x"); f.lab(R, B, "6"); f.lab(A, Q, "5"); f.lab(Q, C, "5"); f.lab(B, C, "4"); lab_up(f, C, Pp, "4")
    it.append((f.svg(), [r"1本の直線が横切る → メネラウス", r"$\dfrac{x}{6}\cdot\dfrac{8}{4}\cdot\dfrac{5}{5}=1$", r"$\dfrac{x}{3}=1$"], r"x=3",
               r"直線 PR は AB，AC，BC の延長と交わる。"))
    pts = ceva(4, 3, 2); A, B, C, O, Pp, Q, R = pts
    ok("4-3a", ratio(A, R, B), 3/4); ok("4-3b", ratio(B, Pp, C), 2/3); ok("4-3", ratio(A, Q, C), 1/2)
    f = ceva_fig(pts)
    it.append((f.svg(), [r"チェバの定理より $\dfrac{3}{4}\cdot\dfrac{2}{3}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$", r"$\dfrac{\mathrm{CQ}}{\mathrm{QA}}=2$"],
               r"\mathrm{AQ}:\mathrm{QC}=1:2", r"AP，BQ，CR は1点で交わる。$\mathrm{AR}:\mathrm{RB}=3:4$，$\mathrm{BP}:\mathrm{PC}=2:3$ のとき，$\mathrm{AQ}:\mathrm{QC}$"))
    pts = mene(1, 3, 4, 3); A, B, C, Pp, Q, R = pts
    ok("4-4a", ratio(B, Pp, C), 4); ok("4-4", ratio(A, Q, C), 4/3)
    f = mene_fig(pts, 22)
    it.append((f.svg(), [r"メネラウスの定理より $\dfrac{1}{3}\cdot\dfrac{4}{1}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$", r"$\dfrac{\mathrm{CQ}}{\mathrm{QA}}=\dfrac{3}{4}$"],
               r"\mathrm{AQ}:\mathrm{QC}=4:3", r"直線 PR が横切る。$\mathrm{AR}:\mathrm{RB}=1:3$，$\mathrm{BP}:\mathrm{PC}=4:1$ のとき，$\mathrm{AQ}:\mathrm{QC}$"))
    return dict(title="その4　まとめ（どちらの定理？）",
        point=r"<b>3本の線が三角形の中の1点で交わる</b> → チェバ。<b>1本の直線が三角形を横切る</b>（辺の延長と交わる）→ メネラウス。<br>"
              r"式の形は同じ。まず<b>どちらの図か</b>を見分けてから式を書く。",
        lead="次の図で，$x$ や比を求めよ。どちらの定理を使うかも考えよう。", items=it)

def page_html(i, Pg):
    cells = ""
    for k, item in enumerate(Pg["items"]):
        fig, steps, a = item[:3]; extra = item[3] if len(item) > 3 else ""
        sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if E.ANS else ''
        cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{extra}</div><div class="fig">{fig}</div>{sol}'
                  f'<div class="ans">答　<span class="v">{"$"+a+"$" if E.ANS else ""}</span></div></div>')
    t = f'数学A チェバ・メネラウス 練習2　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if E.ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div><div class="lead">{Pg["lead"]}</div>'
            f'<div class="grid">{cells}</div><div class="foot">-{i+1}-</div></div>')

def doc(pages): return texdoc(E.CSS + '.sol>div{margin:2.2mm 0}', re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), "".join(page_html(i, Pg) for i, Pg in enumerate(pages))))

if __name__ == "__main__":
    bad = 0
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page()
        for ans, name in [(False, NAME), (True, NAME + "_ans")]:
            E.ANS = ans; Z.CHK.clear()
            pages = [page1(), page2(), page3(), page4()]
            pg.set_content(doc(pages)); pg.wait_for_timeout(400); pg.evaluate("document.fonts.ready")
            over = pg.evaluate("""()=>[...document.querySelectorAll('.cell,.page')].filter(e=>e.scrollHeight>e.clientHeight+1).map(e=>e.textContent.slice(0,25))""")
            if over: bad += 1; print("!! はみ出し", name, over)
            pg.pdf(path=str(Z.OUT / f"{name}.pdf"), prefer_css_page_size=True, print_background=True)
            print(name + ".pdf", "検算", len(Z.CHK), "件OK")
        br.close()
    if bad: raise SystemExit("はみ出しあり")
