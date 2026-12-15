"""高1 数学A 図形の性質「チェバの定理・メネラウスの定理」練習3。12/15（火）の授業（12/15 先生の依頼「今日の教材もチェバ・メネラウスの問題を」）。
A4 縦・4ページ（その1〜その4・各4問）。k1_ceva_mene_1・_2（12/11）と数・形を変えた問題。図は座標から描き、比・長さは座標で確かめる。
問題 pdf/k1_ceva_mene_3.pdf と、赤で答え・途中式を書きこんだ pdf/k1_ceva_mene_3_ans.pdf。
  cd tools && python3 k1_ceva_mene_3.py
その1 チェバの定理／その2 メネラウスの定理／その3 中の線分の比／その4 まとめ（どちらの定理を使うか・CO:OR）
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

NAME = "k1_ceva_mene_3"
CEVA = r"チェバの定理より $\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$"
MENE = r"メネラウスの定理より $\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$"

# ---------- その1 チェバの定理 ----------
def page1():
    it = []
    pts = ceva(1, 2, 3); A, B, C, O, Pp, Q, R = pts
    ok("1-1a", ratio(A, R, B), 2); ok("1-1b", ratio(B, Pp, C), 3/2); ok("1-1", ratio(C, Q, A), 2/6)
    f = ceva_fig(pts); f.lab(A, R, "4"); f.lab(R, B, "2"); f.lab(B, Pp, "3"); f.lab(Pp, C, "2"); f.lab(C, Q, "x"); f.lab(Q, A, "6")
    it.append((f.svg(), [CEVA, r"$\dfrac{4}{2}\cdot\dfrac{3}{2}\cdot\dfrac{x}{6}=1$", r"$\dfrac{x}{2}=1$"], r"x=2"))
    pts = ceva(3, 1, 6); A, B, C, O, Pp, Q, R = pts
    ok("1-2a", ratio(A, R, B), 1/3); ok("1-2b", ratio(A, Q, C), 2); ok("1-2", ratio(B, Pp, C), 6)
    f = ceva_fig(pts)
    it.append((f.svg(), [r"$\dfrac{1}{3}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{1}{2}=1$", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}=6$"],
               r"\mathrm{BP}:\mathrm{PC}=6:1", r"$\mathrm{AR}:\mathrm{RB}=1:3$，$\mathrm{AQ}:\mathrm{QC}=2:1$ のとき，$\mathrm{BP}:\mathrm{PC}$"))
    pts = ceva(4, 2, 1); A, B, C, O, Pp, Q, R = pts
    ok("1-3a", ratio(A, R, B), 2/4); ok("1-3b", ratio(C, Q, A), 8/2); ok("1-3", dist(B, Pp)/dist(Pp, C)*6, 3)
    f = ceva_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "4"); f.lab(B, Pp, "x"); f.lab(Pp, C, "6"); f.lab(C, Q, "8"); f.lab(Q, A, "2")
    it.append((f.svg(), [r"$\dfrac{2}{4}\cdot\dfrac{x}{6}\cdot\dfrac{8}{2}=1$", r"$\dfrac{x}{3}=1$"], r"x=3"))
    pts = ceva(6, 4, 3); A, B, C, O, Pp, Q, R = pts
    ok("1-4a", ratio(A, R, B), 2/3); ok("1-4b", ratio(B, Pp, C), 3/4); ok("1-4", ratio(A, Q, C), 1/2)
    f = ceva_fig(pts)
    it.append((f.svg(), [r"$\dfrac{2}{3}\cdot\dfrac{3}{4}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$", r"$\dfrac{\mathrm{CQ}}{\mathrm{QA}}=2$"],
               r"\mathrm{AQ}:\mathrm{QC}=1:2", r"$\mathrm{AR}:\mathrm{RB}=2:3$，$\mathrm{BP}:\mathrm{PC}=3:4$ のとき，$\mathrm{AQ}:\mathrm{QC}$"))
    return dict(title="その1　チェバの定理",
        point=r"3本の線が1点 O で交わるとき　<span class=nw>$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$</span><br>"
              r"A から出発して，<b>頂点 → 分点 → 頂点 → …</b> と三角形を1周して A にもどる。比が出たら，<b>どちらが分子か</b>に気をつける。",
        lead="次の図で，AP，BQ，CR は1点 O で交わっている。$x$ や比を求めよ。", items=it)

# ---------- その2 メネラウスの定理 ----------
def page2():
    it = []
    pts = mene(1, 1, 3, 1); A, B, C, Pp, Q, R = pts
    ok("2-1", dist(C, Pp)/dist(B, C)*8, 4)
    f = mene_fig(pts); f.lab(A, R, "3"); f.lab(R, B, "3"); f.lab(A, Q, "6"); f.lab(Q, C, "2"); f.lab(B, C, "8"); lab_up(f, C, Pp, "x")
    it.append((f.svg(), [MENE, r"$\dfrac{3}{3}\cdot\dfrac{8+x}{x}\cdot\dfrac{2}{6}=1$", r"$8+x=3x$"], r"x=4"))
    pts = mene(3, 4, 3, 2); A, B, C, Pp, Q, R = pts
    ok("2-2a", dist(B, C), dist(C, Pp)); ok("2-2", ratio(A, R, B), 3/4)
    f = mene_fig(pts)
    it.append((f.svg(), [r"$\mathrm{BC}=\mathrm{CP}$ より $\mathrm{BP}:\mathrm{PC}=2:1$", r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{2}{1}\cdot\dfrac{2}{3}=1$",
                          r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}=\dfrac{3}{4}$"], r"\mathrm{AR}:\mathrm{RB}=3:4",
               r"$\mathrm{BC}=\mathrm{CP}$，$\mathrm{AQ}:\mathrm{QC}=3:2$ のとき，$\mathrm{AR}:\mathrm{RB}$"))
    pts = mene(2, 3, 8, 3); A, B, C, Pp, Q, R = pts
    ok("2-3a", dist(C, Pp)/dist(B, C)*6, 2); ok("2-3", ratio(A, Q, C)*3, 8)
    f = mene_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "3"); f.lab(A, Q, "x"); f.lab(Q, C, "3"); f.lab(B, C, "6"); lab_up(f, C, Pp, "2")
    it.append((f.svg(), [r"$\mathrm{BP}=6+2=8$", r"$\dfrac{2}{3}\cdot\dfrac{8}{2}\cdot\dfrac{3}{x}=1$", r"$\dfrac{8}{x}=1$"], r"x=8"))
    pts = mene(1, 2, 4, 3); A, B, C, Pp, Q, R = pts
    ok("2-4a", ratio(B, Pp, C), 8/3); ok("2-4", dist(B, C)/dist(C, Pp), 5/3)
    f = mene_fig(pts)
    it.append((f.svg(), [r"$\dfrac{1}{2}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{3}{4}=1$ より $\dfrac{\mathrm{BP}}{\mathrm{PC}}=\dfrac{8}{3}$",
                          r"$\mathrm{BP}:\mathrm{PC}=8:3$ だから", r"$\mathrm{BC}:\mathrm{CP}=(8-3):3$"], r"\mathrm{BC}:\mathrm{CP}=5:3",
               r"$\mathrm{AR}:\mathrm{RB}=1:2$，$\mathrm{AQ}:\mathrm{QC}=4:3$ のとき，$\mathrm{BC}:\mathrm{CP}$"))
    return dict(title="その2　メネラウスの定理",
        point=r"直線が三角形の辺（またはその延長）と R，P，Q で交わるとき　<span class=nw>$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$</span><br>"
              r"BP は「B から P まで」＝$\mathrm{BC}+\mathrm{CP}$。BP:PC がわかれば，BC:CP は <b>(BP−PC):PC</b>。",
        lead="次の図で，直線 PR は AB，AC，BC の延長とそれぞれ R，Q，P で交わっている。$x$ や比を求めよ。", items=it)

# ---------- その3 中の線分の比 ----------
def inter(p1, p2, p3, p4):
    d = (p1[0]-p2[0])*(p3[1]-p4[1]) - (p1[1]-p2[1])*(p3[0]-p4[0])
    s = ((p1[0]-p3[0])*(p3[1]-p4[1]) - (p1[1]-p3[1])*(p3[0]-p4[0])) / d
    return lerp(p1, p2, s)

def page3():
    from k1_sankaku_shin_1 import tick
    it = []
    pts = ceva(1, 1, 3); A, B, C, O, Pp, Q, R = pts
    ok("3-1", ratio(B, Pp, C), 3); ok("3-2", ratio(A, O, Pp), 4)
    def fig():
        f = F(33); f.poly(A, B, C); f.seg(B, Q, 1.2); f.seg(C, R, 1.2); f.seg(A, Pp, 1.2, dash=True); f.dot(O, r=2)
        for p in (Pp, Q, R): f.dot(p, r=2)
        names(f, A, B, C); f.name(Pp, "P", (0, -1)); f.name(Q, "Q", (1, .5)); f.name(R, "R", (-1, .5)); f.text(add(O, (-12/f.s, 10/f.s)), "O", 13)
        tick(f, A, R); tick(f, R, B)
        return f
    q = r"R は AB の中点，$\mathrm{AQ}:\mathrm{QC}=3:1$。BQ と CR の交点を O，AO と BC の交点を P とする。"
    it.append((fig().svg(), [r"チェバの定理より $\dfrac{1}{1}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{1}{3}=1$", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}=3$"],
               r"\mathrm{BP}:\mathrm{PC}=3:1", q + r"$\mathrm{BP}:\mathrm{PC}$ を求めよ。"))
    it.append((fig().svg(), [r"△ABP と直線 RC でメネラウスの定理", r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BC}}{\mathrm{CP}}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$",
                             r"$\dfrac{1}{1}\cdot\dfrac{4}{1}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$ より $\dfrac{\mathrm{PO}}{\mathrm{OA}}=\dfrac{1}{4}$"],
               r"\mathrm{AO}:\mathrm{OP}=4:1", q + r"(1) を使って $\mathrm{AO}:\mathrm{OP}$ を求めよ。"))
    A, B, C = TRI; Pp = lerp(B, C, 1/3); Q = lerp(A, C, 2/3); O = inter(A, Pp, B, Q)
    ok("3-3", ratio(A, O, Pp), 6); ok("3-4", ratio(B, O, Q), 3/4)
    def fig2():
        f = F(33); f.poly(A, B, C); f.seg(A, Pp, 1.2); f.seg(B, Q, 1.2); f.dot(O, r=2); f.dot(Pp, r=2); f.dot(Q, r=2)
        names(f, A, B, C); f.name(Pp, "P", (0, -1)); f.name(Q, "Q", (1, .5)); f.text(add(O, (12/f.s, 8/f.s)), "O", 13)
        return f
    q = r"$\mathrm{BP}:\mathrm{PC}=1:2$，$\mathrm{AQ}:\mathrm{QC}=2:1$。AP と BQ の交点を O とする。"
    it.append((fig2().svg(), [r"△APC と直線 BQ でメネラウスの定理", r"$\dfrac{\mathrm{AO}}{\mathrm{OP}}\cdot\dfrac{\mathrm{PB}}{\mathrm{BC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$",
                              r"$\dfrac{\mathrm{AO}}{\mathrm{OP}}\cdot\dfrac{1}{3}\cdot\dfrac{1}{2}=1$ より $\dfrac{\mathrm{AO}}{\mathrm{OP}}=6$"],
               r"\mathrm{AO}:\mathrm{OP}=6:1", q + r"$\mathrm{AO}:\mathrm{OP}$ を求めよ。"))
    it.append((fig2().svg(), [r"△BCQ と直線 AP でメネラウスの定理", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CA}}{\mathrm{AQ}}\cdot\dfrac{\mathrm{QO}}{\mathrm{OB}}=1$",
                              r"$\dfrac{1}{2}\cdot\dfrac{3}{2}\cdot\dfrac{\mathrm{QO}}{\mathrm{OB}}=1$ より $\dfrac{\mathrm{QO}}{\mathrm{OB}}=\dfrac{4}{3}$"],
               r"\mathrm{BO}:\mathrm{OQ}=3:4", q + r"$\mathrm{BO}:\mathrm{OQ}$ を求めよ。"))
    return dict(title="その3　中の線分の比を求める",
        point=r"AO:OP のような<b>中の線分の比</b>は，その線分をふくむ<b>三角形</b>と，それを<b>横切る直線</b>を見つけてメネラウス。<br>"
              r"例：AO:OP → △ABP と直線 RC（または △APC と直線 BQ）。三角形の<b>頂点 → 交点 → 頂点 → …</b> と1周する。",
        lead="次の問いに答えよ。", items=it)

# ---------- その4 まとめ ----------
def page4():
    from k1_sankaku_shin_1 import tick
    it = []
    pts = ceva(1, 1, 2); A, B, C, O, Pp, Q, R = pts
    ok("4-1a", ratio(B, Pp, C), 6/3); ok("4-1b", ratio(C, Q, A), 2/4); ok("4-1", dist(A, R)/dist(R, B)*4, 4)
    f = ceva_fig(pts); f.lab(A, R, "x"); f.lab(R, B, "4"); f.lab(B, Pp, "6"); f.lab(Pp, C, "3"); f.lab(C, Q, "2"); f.lab(Q, A, "4")
    it.append((f.svg(), [r"3本の線が1点で交わる → チェバ", r"$\dfrac{x}{4}\cdot\dfrac{6}{3}\cdot\dfrac{2}{4}=1$", r"$\dfrac{x}{4}=1$"], r"x=4",
               r"AP，BQ，CR は1点 O で交わる。"))
    pts = mene(1, 2, 2, 2); A, B, C, Pp, Q, R = pts
    ok("4-2", dist(B, C), dist(C, Pp)); ok("4-2x", ratio(C, Q, A)*2, 2)
    f = mene_fig(pts); f.lab(A, R, "1"); f.lab(R, B, "2"); f.lab(A, Q, "2"); f.lab(Q, C, "x"); f.lab(B, C, "3"); lab_up(f, C, Pp, "3")
    it.append((f.svg(), [r"1本の直線が横切る → メネラウス", r"$\dfrac{1}{2}\cdot\dfrac{6}{3}\cdot\dfrac{x}{2}=1$", r"$\dfrac{x}{2}=1$"], r"x=2",
               r"直線 PR は AB，AC，BC の延長と交わる。"))
    pts = ceva(3, 3, 2); A, B, C, O, Pp, Q, R = pts
    ok("4-3a", ratio(A, R, B), 1); ok("4-3b", ratio(A, Q, C), 2/3); ok("4-3", ratio(C, O, R), 3)
    f = F(33); f.poly(A, B, C); f.seg(B, Q, 1.2); f.seg(C, R, 1.2); f.dot(O, r=2); f.dot(Q, r=2); f.dot(R, r=2)
    names(f, A, B, C); f.name(Q, "Q", (1, .5)); f.name(R, "R", (-1, .5)); f.text(add(O, (0, 14/f.s)), "O", 13)
    tick(f, A, R); tick(f, R, B)
    it.append((f.svg(), [r"△ARC と直線 BQ でメネラウスの定理", r"$\dfrac{\mathrm{AB}}{\mathrm{BR}}\cdot\dfrac{\mathrm{RO}}{\mathrm{OC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$",
                         r"$\dfrac{2}{1}\cdot\dfrac{\mathrm{RO}}{\mathrm{OC}}\cdot\dfrac{3}{2}=1$ より $\dfrac{\mathrm{RO}}{\mathrm{OC}}=\dfrac{1}{3}$"],
               r"\mathrm{CO}:\mathrm{OR}=3:1", r"R は AB の中点，$\mathrm{AQ}:\mathrm{QC}=2:3$。BQ と CR の交点を O とするとき，$\mathrm{CO}:\mathrm{OR}$"))
    pts = ceva(1, 3, 3); A, B, C, O, Pp, Q, R = pts
    ok("4-4a", ratio(A, R, B), 3); ok("4-4b", ratio(B, Pp, C), 1); ok("4-4", ratio(A, Q, C), 3)
    f = ceva_fig(pts); tick(f, B, Pp); tick(f, Pp, C)
    it.append((f.svg(), [r"チェバの定理より $\dfrac{3}{1}\cdot\dfrac{1}{1}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$", r"$\dfrac{\mathrm{CQ}}{\mathrm{QA}}=\dfrac{1}{3}$"],
               r"\mathrm{AQ}:\mathrm{QC}=3:1", r"AP，BQ，CR は1点で交わる。$\mathrm{AR}:\mathrm{RB}=3:1$，P は BC の中点のとき，$\mathrm{AQ}:\mathrm{QC}$"))
    return dict(title="その4　まとめ（どちらの定理？）",
        point=r"<b>3本の線が三角形の中の1点で交わる</b> → チェバ。<b>1本の直線が三角形を横切る</b> → メネラウス。<br>"
              r"CO:OR のような中の線分の比は，<b>CO と OR をふくむ三角形</b>（△ARC）と<b>横切る直線</b>（BQ）でメネラウス。",
        lead="次の図で，$x$ や比を求めよ。どちらの定理を使うかも考えよう。", items=it)

def page_html(i, Pg):
    cells = ""
    for k, item in enumerate(Pg["items"]):
        fig, steps, a = item[:3]; extra = item[3] if len(item) > 3 else ""
        sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if E.ANS else ''
        cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{extra}</div><div class="fig">{fig}</div>{sol}'
                  f'<div class="ans">答　<span class="v">{"$"+a+"$" if E.ANS else ""}</span></div></div>')
    t = f'数学A チェバ・メネラウス 練習3　{Pg["title"]}'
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
