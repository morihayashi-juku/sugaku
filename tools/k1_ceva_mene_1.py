"""高1 数学A 図形の性質「チェバの定理・メネラウスの定理」と、外心〜メネラウスの定理の復習。12/11（金）の授業（先生は「木曜」と依頼・12/7）。
A4 縦・4ページ（その1〜その4・各4問）。各ページの上にポイント。図は座標から描き、答え（比・長さ）は図の座標で確かめる。
問題 pdf/k1_ceva_mene_1.pdf と、赤で答え・途中式を書きこんだ pdf/k1_ceva_mene_1_ans.pdf。
  cd tools && python3 k1_ceva_mene_1.py
その1 チェバの定理／その2 メネラウスの定理／その3 外心・内心・重心の復習／その4 まとめ（チェバ＋メネラウス）。
"""
import re
from playwright.sync_api import sync_playwright
import k1_zukei_teiki_1 as Z
import k1_en_seishitsu_1 as E
from k1_zukei_teiki_1 import P, add, sub, mul, lerp, dist, angle_at, tri_angles, circumcenter, incenter, ok
from k1_en_seishitsu_1 import F
from k1_sankaku_shin_1 import names, tick, centroid, ang_ok
from texlib import tex, doc as texdoc

NAME = "k1_ceva_mene_1"
TRI = (P(2.0, 4.2), P(0, 0), P(6, 0))

def wsum(ws, pts):
    s = sum(ws); return P(sum(w*p[0] for w, p in zip(ws, pts))/s, sum(w*p[1] for w, p in zip(ws, pts))/s)
def collinear(a, b, c): return abs((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])) < 1e-9
def ratio(a, m, b): return dist(a, m)/dist(m, b)

def ceva(al, be, ga):
    A, B, C = TRI
    O = wsum((al, be, ga), (A, B, C))
    Pp, Q, R = wsum((be, ga), (B, C)), wsum((al, ga), (A, C)), wsum((al, be), (A, B))
    assert collinear(A, O, Pp) and collinear(B, O, Q) and collinear(C, O, R)
    return A, B, C, O, Pp, Q, R

def ceva_fig(pts, scale=33):
    A, B, C, O, Pp, Q, R = pts
    f = F(scale); f.poly(A, B, C); f.seg(A, Pp, 1.2); f.seg(B, Q, 1.2); f.seg(C, R, 1.2); f.dot(O, r=2)
    for p in (Pp, Q, R): f.dot(p, r=2)
    names(f, A, B, C); f.name(Pp, "P", (0, -1)); f.name(Q, "Q", (1, .5)); f.name(R, "R", (-1, .5))
    f.text(add(O, (10/f.s, 10/f.s)), "O", 13)
    return f

def mene(ar, rb, aq, qc):
    """AB 上の R（AR:RB）、AC 上の Q（AQ:QC）を通る直線と BC の延長の交点 P。"""
    A, B, C = TRI
    R, Q = lerp(A, B, ar/(ar+rb)), lerp(A, C, aq/(aq+qc))
    t = -R[1]/(Q[1]-R[1]); Pp = lerp(R, Q, t)
    assert abs(Pp[1]) < 1e-9 and Pp[0] > C[0]
    return A, B, C, Pp, Q, R

def lab_up(f, a, b, s):
    c0 = f.ctr; f.ctr = None; f.lab(a, b, s, 1, .3); f.ctr = c0

def mene_fig(pts, scale=26):
    A, B, C, Pp, Q, R = pts
    f = F(scale); f.poly(A, B, C); f.seg(C, Pp, 1.4); f.seg(R, Pp, 1.4)
    for p in (Pp, Q, R): f.dot(p, r=2)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.5)); f.name(C, "C", (0, -1)); f.name(Pp, "P", (1, -.6)); f.name(Q, "Q", (1, .6)); f.name(R, "R", (-1, .4))
    return f

# ---------- その1 チェバの定理 ----------
def page1():
    it = []
    pts = ceva(2, 3, 4); A, B, C, O, Pp, Q, R = pts
    ok("1-1a", ratio(A, R, B), 3/2); ok("1-1b", ratio(B, Pp, C), 4/3); ok("1-1", ratio(C, Q, A), 3/6)
    f = ceva_fig(pts); f.lab(A, R, "3"); f.lab(R, B, "2"); f.lab(B, Pp, "4"); f.lab(Pp, C, "3"); f.lab(C, Q, "x"); f.lab(Q, A, "6")
    it.append((f.svg(), [r"チェバの定理より $\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$",
                          r"$\dfrac{3}{2}\cdot\dfrac{4}{3}\cdot\dfrac{x}{6}=1$", r"$\dfrac{x}{3}=1$"], r"x=3"))
    pts = ceva(2, 1, 3); A, B, C, O, Pp, Q, R = pts
    ok("1-2a", ratio(A, R, B), 1/2); ok("1-2b", ratio(A, Q, C), 3/2); ok("1-2", ratio(B, Pp, C), 3)
    f = ceva_fig(pts)
    it.append((f.svg(), [r"$\dfrac{1}{2}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{2}{3}=1$", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}=3$"],
               r"\mathrm{BP}:\mathrm{PC}=3:1", r"$\mathrm{AR}:\mathrm{RB}=1:2$，$\mathrm{AQ}:\mathrm{QC}=3:2$ のとき，$\mathrm{BP}:\mathrm{PC}$"))
    pts = ceva(3, 2, 4); A, B, C, O, Pp, Q, R = pts
    ok("1-3a", ratio(A, R, B), 4/6); ok("1-3b", ratio(C, Q, A), 3/4); ok("1-3", ratio(B, Pp, C), 8/4)
    f = ceva_fig(pts); f.lab(A, R, "4"); f.lab(R, B, "6"); f.lab(B, Pp, "x"); f.lab(Pp, C, "4"); f.lab(C, Q, "3"); f.lab(Q, A, "4")
    it.append((f.svg(), [r"$\dfrac{4}{6}\cdot\dfrac{x}{4}\cdot\dfrac{3}{4}=1$", r"$\dfrac{x}{8}=1$"], r"x=8"))
    pts = ceva(1, 2, 2); A, B, C, O, Pp, Q, R = pts
    ok("1-4a", ratio(A, R, B), 2); ok("1-4b", ratio(A, Q, C), 2); ok("1-4", ratio(B, Pp, C), 1)
    f = ceva_fig(pts)
    it.append((f.svg(), [r"$\dfrac{2}{1}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{1}{2}=1$", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}=1$（P は BC の中点）"],
               r"\mathrm{BP}:\mathrm{PC}=1:1", r"$\mathrm{AR}:\mathrm{RB}=2:1$，$\mathrm{AQ}:\mathrm{QC}=2:1$ のとき，$\mathrm{BP}:\mathrm{PC}$"))
    return dict(title="その1　チェバの定理",
        point=r"△ABC の頂点から引いた3本の線が1点 O で交わるとき　"
              r"<span class=nw>$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$</span><br>"
              r"A → R → B → P → C → Q → A と，<b>頂点と分点を交互に</b>三角形を1周する。",
        lead="次の図で，AP，BQ，CR は1点 O で交わっている。$x$ や比を求めよ。", items=it)

# ---------- その2 メネラウスの定理 ----------
def page2():
    it = []
    pts = mene(2, 1, 5, 1); A, B, C, Pp, Q, R = pts
    ok("2-1", ratio(B, Pp, C), 5/2); ok("2-1x", dist(C, Pp)/dist(B, C)*6, 4)
    f = mene_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "1"); f.lab(A, Q, "5"); f.lab(Q, C, "1"); f.lab(B, C, "6"); lab_up(f, C, Pp, "x")
    it.append((f.svg(), [r"メネラウスの定理より $\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$",
                          r"$\dfrac{2}{1}\cdot\dfrac{6+x}{x}\cdot\dfrac{1}{5}=1$", r"$2(6+x)=5x$"], r"x=4"))
    pts = mene(1, 2, 2, 1); A, B, C, Pp, Q, R = pts
    ok("2-2a", ratio(B, Pp, C), 4); ok("2-2", ratio(C, Q, A), 1/2)
    f = mene_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "4"); f.lab(B, C, "6"); lab_up(f, C, Pp, "2"); f.lab(A, Q, "6"); f.lab(Q, C, "x")
    it.append((f.svg(), [r"$\mathrm{BP}=6+2=8$", r"$\dfrac{2}{4}\cdot\dfrac{8}{2}\cdot\dfrac{x}{6}=1$", r"$\dfrac{x}{3}=1$"], r"x=3"))
    pts = mene(3, 2, 3, 1); A, B, C, Pp, Q, R = pts
    ok("2-3", ratio(B, Pp, C), 2)
    f = mene_fig(pts)
    it.append((f.svg(), [r"$\dfrac{3}{2}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{1}{3}=1$", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}=2$"],
               r"\mathrm{BP}:\mathrm{PC}=2:1", r"$\mathrm{AR}:\mathrm{RB}=3:2$，$\mathrm{AQ}:\mathrm{QC}=3:1$ のとき，$\mathrm{BP}:\mathrm{PC}$"))
    pts = mene(1, 1, 2, 1); A, B, C, Pp, Q, R = pts
    ok("2-4", ratio(B, Pp, C), 2); ok("2-4 BC=CP", dist(B, C), dist(C, Pp))
    f = mene_fig(pts); f.lab(B, C, "5"); lab_up(f, C, Pp, "x")
    it.append((f.svg(), [r"$\dfrac{1}{1}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{1}{2}=1$ より $\mathrm{BP}:\mathrm{PC}=2:1$",
                          r"$(5+x):x=2:1$", r"$5+x=2x$"], r"x=5", r"R は AB の中点，$\mathrm{AQ}:\mathrm{QC}=2:1$"))
    return dict(title="その2　メネラウスの定理",
        point=r"△ABC の辺（またはその延長）と1本の直線が R，P，Q で交わるとき　"
              r"<span class=nw>$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$</span><br>"
              r"チェバと同じ形。P は辺 BC の<b>延長上</b>にあるので，BP は BC＋CP になる。",
        lead="次の図で，直線 PR は AB，AC，BC の延長とそれぞれ R，Q，P で交わっている。$x$ や比を求めよ。", items=it)

# ---------- その3 外心・内心・重心の復習 ----------
def page3():
    it = []
    A, B, C = tri_angles(75, 50); O = circumcenter(A, B, C)
    ang_ok("3-1a", B, O, C, 15); ang_ok("3-1b", C, O, A, 40); ang_ok("3-1", A, B, O, 35)
    f = F(200); f.poly(A, B, C); f.circle(O, dist(O, A), 1.2); f.seg(O, A, 1.2); f.seg(O, B, 1.2); f.seg(O, C, 1.2); f.dot(O, r=2)
    names(f, A, B, C); f.text(add(O, (0, -16/f.s)), "O", 14)
    f.angmark(B, O, C, "15°", .6); f.angmark(C, O, A, "40°"); f.angmark(A, B, O, "x")
    it.append((f.svg(), [r"$\mathrm{OA}=\mathrm{OB}=\mathrm{OC}$ より", r"$2(x+15^\circ+40^\circ)=180^\circ$"], r"x=35^\circ", r"O は外心"))
    A, B, C = tri_angles(65, 60); O = circumcenter(A, B, C)
    ang_ok("3-2a", O, B, C, 130); ang_ok("3-2", A, B, C, 65)
    f = F(200); f.poly(A, B, C); f.circle(O, dist(O, A), 1.2); f.seg(O, B, 1.2); f.seg(O, C, 1.2); f.dot(O, r=2)
    names(f, A, B, C); f.text(add(O, (0, 16/f.s)), "O", 14)
    f.angmark(O, B, C, "130°", .25); f.angmark(A, B, C, "x")
    it.append((f.svg(), [r"$\angle\mathrm{BOC}=2\angle\mathrm{A}$", r"$x=130^\circ\div 2$"], r"x=65^\circ", r"O は外心"))
    A, B, C = tri_angles(50, 70); I = incenter(A, B, C)
    ang_ok("3-3", I, B, C, 115)
    f = F(200); f.poly(A, B, C); f.circle(I, I[1], 1.2); f.seg(I, B, 1.2); f.seg(I, C, 1.2); f.dot(I, r=2)
    names(f, A, B, C); f.text(add(I, (0, 14/f.s)), "I", 14)
    f.angmark(A, B, C, "50°"); f.angmark(I, B, C, "x", .22)
    it.append((f.svg(), [r"$\angle\mathrm{B}+\angle\mathrm{C}=130^\circ$", r"$\angle\mathrm{IBC}+\angle\mathrm{ICB}=65^\circ$", r"$x=180^\circ-65^\circ$"],
               r"x=115^\circ", r"I は内心"))
    A, B, C = TRI; G = centroid(A, B, C); D = lerp(B, C, .5)
    ok("3-4", dist(A, G)/dist(A, D)*12, 8)
    f = F(33); f.poly(A, B, C); f.seg(A, D, 1.3); f.dot(G, r=2.2); tick(f, B, D); tick(f, D, C)
    names(f, A, B, C); f.name(D, "D", (0, -1)); f.text(add(G, (12/f.s, 4/f.s)), "G", 14)
    f.ctr = None; f.arc(A, D, "12", 1, .3); f.lab(A, G, "x", -1, .3)
    it.append((f.svg(), [r"$\mathrm{AG}:\mathrm{GD}=2:1$", r"$x=12\times\dfrac{2}{3}$"], r"x=8", r"G は重心，D は BC の中点"))
    return dict(title="その3　復習（外心・内心・重心）",
        point=r"<b>外心</b>＝外接円の中心（$\mathrm{OA}=\mathrm{OB}=\mathrm{OC}$，$\angle\mathrm{BOC}=2\angle\mathrm{A}$）　<b>内心</b>＝内接円の中心（角の二等分線）<br>"
              r"<b>重心</b>＝中線の交点（$2:1$）",
        lead="次の図で，$x$ を求めよ。", items=it)

# ---------- その4 まとめ ----------
def page4():
    it = []
    pts = ceva(2, 1, 2); A, B, C, O, Pp, Q, R = pts
    ok("4-1", ratio(B, Pp, C), 2); ok("4-2", ratio(A, O, Pp), 3/2)
    def fig():
        f = F(33); f.poly(A, B, C); f.seg(B, Q, 1.2); f.seg(C, R, 1.2); f.seg(A, Pp, 1.2, dash=True); f.dot(O, r=2)
        for p in (Pp, Q, R): f.dot(p, r=2)
        names(f, A, B, C); f.name(Pp, "P", (0, -1)); f.name(Q, "Q", (1, .5)); f.name(R, "R", (-1, .5)); f.text(add(O, (10/f.s, 10/f.s)), "O", 13)
        return f
    q12 = r"$\mathrm{AR}:\mathrm{RB}=1:2$，$\mathrm{AQ}:\mathrm{QC}=1:1$。BQ と CR の交点を O，AO と BC の交点を P とする。"
    it.append((fig().svg(), [r"チェバの定理より $\dfrac{1}{2}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{1}{1}=1$", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}=2$"],
               r"\mathrm{BP}:\mathrm{PC}=2:1", q12 + r"$\mathrm{BP}:\mathrm{PC}$ を求めよ。"))
    it.append((fig().svg(), [r"△ABP と直線 RC でメネラウスの定理", r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BC}}{\mathrm{CP}}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$",
                               r"$\dfrac{1}{2}\cdot\dfrac{3}{1}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$ より $\dfrac{\mathrm{PO}}{\mathrm{OA}}=\dfrac{2}{3}$"],
               r"\mathrm{AO}:\mathrm{OP}=3:2", q12 + r"(1) の結果を使って $\mathrm{AO}:\mathrm{OP}$ を求めよ。"))
    A, B, C = TRI; R = lerp(A, B, .5); Pp = lerp(B, C, 3/5)
    t = None
    # AP と CR の交点 O
    def inter(p1, p2, p3, p4):
        d = (p1[0]-p2[0])*(p3[1]-p4[1]) - (p1[1]-p2[1])*(p3[0]-p4[0])
        s = ((p1[0]-p3[0])*(p3[1]-p4[1]) - (p1[1]-p3[1])*(p3[0]-p4[0])) / d
        return lerp(p1, p2, s)
    O = inter(A, Pp, C, R)
    ok("4-3", ratio(A, O, Pp), 5/2); ok("4-4", ratio(C, O, R), 4/3)
    def fig2():
        f = F(33); f.poly(A, B, C); f.seg(A, Pp, 1.2); f.seg(C, R, 1.2); f.dot(O, r=2); f.dot(Pp, r=2); f.dot(R, r=2)
        names(f, A, B, C); f.name(Pp, "P", (0, -1)); f.name(R, "R", (-1, .5)); f.text(add(O, (8/f.s, 12/f.s)), "O", 13)
        tick(f, A, R); tick(f, R, B)
        return f
    q34 = r"R は AB の中点，$\mathrm{BP}:\mathrm{PC}=3:2$。AP と CR の交点を O とする。"
    it.append((fig2().svg(), [r"△ABP と直線 RC でメネラウスの定理", r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BC}}{\mathrm{CP}}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$",
                                r"$\dfrac{1}{1}\cdot\dfrac{5}{2}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$ より $\dfrac{\mathrm{PO}}{\mathrm{OA}}=\dfrac{2}{5}$"],
               r"\mathrm{AO}:\mathrm{OP}=5:2", q34 + r"$\mathrm{AO}:\mathrm{OP}$ を求めよ。"))
    it.append((fig2().svg(), [r"△BCR と直線 AP でメネラウスの定理", r"$\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CO}}{\mathrm{OR}}\cdot\dfrac{\mathrm{RA}}{\mathrm{AB}}=1$",
                                r"$\dfrac{3}{2}\cdot\dfrac{\mathrm{CO}}{\mathrm{OR}}\cdot\dfrac{1}{2}=1$ より $\dfrac{\mathrm{CO}}{\mathrm{OR}}=\dfrac{4}{3}$"],
               r"\mathrm{CO}:\mathrm{OR}=4:3", q34 + r"$\mathrm{CO}:\mathrm{OR}$ を求めよ。"))
    return dict(title="その4　まとめ（チェバ＋メネラウス）",
        point=r"3本の線が1点で交わる → <b>チェバ</b>。1本の直線が三角形を横切る → <b>メネラウス</b>。<br>"
              r"内側の線分の比（AO:OP など）は，<b>小さい三角形と，それを横切る直線</b>を見つけてメネラウスを使う。",
        lead="次の問いに答えよ。", items=it)

def page_html(i, Pg):
    cells = ""
    for k, item in enumerate(Pg["items"]):
        fig, steps, a = item[:3]; extra = item[3] if len(item) > 3 else ""
        sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if E.ANS else ''
        cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{extra}</div><div class="fig">{fig}</div>{sol}'
                  f'<div class="ans">答　<span class="v">{"$"+a+"$" if E.ANS else ""}</span></div></div>')
    t = f'数学A 図形の性質　チェバ・メネラウスと復習　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if E.ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div><div class="lead">{Pg["lead"]}</div>'
            f'<div class="grid">{cells}</div><div class="foot">-{i+1}-</div></div>')

def doc(pages): return texdoc(E.CSS + '.sol>div{margin:2.8mm 0}', re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), "".join(page_html(i, Pg) for i, Pg in enumerate(pages))))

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
