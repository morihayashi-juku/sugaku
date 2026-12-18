"""高1 数学A 図形の性質「ここまでの復習」。12/18（金）の授業（12/18 先生の依頼「高1のここまでの復習のプリントを4ページで」）。
A4 縦・4ページ（その1〜その4・各4問）。12/1〜12/15 のプリント（三角形と比・外心内心重心・チェバ／メネラウス・円）の復習で、前のプリントと数を変えた。
図は座標から描き、答えは図の座標で確かめる。問題 pdf/k1_fukushuu_zukei_1.pdf と、赤で答え・途中式を書きこんだ pdf/k1_fukushuu_zukei_1_ans.pdf。
  cd tools && python3 k1_fukushuu_zukei_1.py
その1 三角形と比／その2 外心・内心・重心／その3 チェバ・メネラウス／その4 円（円周角・内接四角形・接線・内接円）
"""
import math, re
from playwright.sync_api import sync_playwright
import k1_zukei_teiki_1 as Z
import k1_en_seishitsu_1 as E
from k1_zukei_teiki_1 import P, add, sub, mul, lerp, dist, unit, tri_sides, tri_angles, circumcenter, incenter, ok
from k1_en_seishitsu_1 import C, ang_ok
from k1_sankaku_shin_1 import names, tick, centroid
from k1_ceva_mene_1 import TRI, ratio, ceva, ceva_fig, mene, mene_fig, lab_up
from k1_en_naisetsu_1 import F, incircle_fig, inter
from texlib import tex, doc as texdoc

NAME = "k1_fukushuu_zukei_1"
O0 = P(0, 0)

# ---------- その1 三角形と比 ----------
def page1():
    it = []
    A, B, Cc = P(2.2, 4.4), P(0, 0), P(6.6, 0)
    D, Ee = lerp(A, B, 4/6), lerp(A, Cc, 4/6)
    ok("1-1", dist(D, Ee)/dist(B, Cc)*9, 6)
    f = F(30); f.poly(A, B, Cc); f.seg(D, Ee, 1.6); f.par(D, Ee); f.par(B, Cc)
    names(f, A, B, Cc); f.name(D, "D", (-1, .3)); f.name(Ee, "E", (1, .3))
    f.lab(A, D, "4"); f.lab(D, B, "2"); f.lab(B, Cc, "9"); f.ctr = None; f.lab(D, Ee, "x", 1, .3)
    it.append((f.svg(), [r"$\mathrm{AD}:\mathrm{AB}=\mathrm{DE}:\mathrm{BC}$", r"$4:6=x:9$", r"$6x=36$"], r"x=6", r"DE∥BC"))
    A, B, Cc = tri_sides(10, 6, 9); D = lerp(B, Cc, .6)
    ok("1-2a", dist(B, D), 6); ok("1-2b", math.degrees(math.acos(max(-1, min(1, (lambda u, v: u[0]*v[0]+u[1]*v[1])(unit(sub(B, A)), unit(sub(D, A))))))),
                                   math.degrees(math.acos(max(-1, min(1, (lambda u, v: u[0]*v[0]+u[1]*v[1])(unit(sub(Cc, A)), unit(sub(D, A))))))))
    f = F(24); f.poly(A, B, Cc); f.seg(A, D, 1.4); f.bis_dots(A, B, D, Cc)
    names(f, A, B, Cc); f.name(D, "D", (0, -1)); f.lab(A, B, "9"); f.lab(Cc, A, "6"); f.ctr = None; f.arc(B, Cc, "10", -1, .6); f.lab(B, D, "x", 1, .3)
    it.append((f.svg(), [r"$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}=9:6=3:2$", r"$x=10\times\dfrac{3}{5}$"], r"x=6", r"AD は ∠A の二等分線"))
    A, B = P(0, 0), P(12, 0); Pp, Q = P(8, 0), P(18, 0)
    ok("1-3a", dist(A, Pp)/dist(Pp, B), 2); ok("1-3b", dist(A, Q)/dist(Q, B), 3); ok("1-3", dist(Pp, Q), 10)
    f = F(13); f.seg(A, Q, 1.6)
    for p, n in ((A, "A"), (B, "B"), (Pp, "P"), (Q, "Q")): f.dot(p, r=2.4); f.name(p, n, (0, 1))
    f.arc(A, B, "12", -1, .5)
    it.append((f.svg(), [r"$\mathrm{AP}=12\times\dfrac{2}{3}=8$", r"Q は外分なので $\mathrm{AQ}:\mathrm{QB}=3:1$，$\mathrm{AB}$ は $3-1=2$ つ分",
                          r"1つ分 $=12\div2=6$，$\mathrm{AQ}=6\times3=18$", r"$\mathrm{PQ}=18-8$"], r"\mathrm{PQ}=10",
               r"$\mathrm{AB}=12$。AB を $2:1$ に内分する点を P，$3:1$ に外分する点を Q とするとき，PQ の長さ"))
    A, B, Cc = tri_sides(5, 4, 6); D = add(Cc, mul(unit(sub(Cc, B)), 10)); Ee = add(A, mul(unit(sub(A, B)), 1.6))
    ok("1-4", dist(B, D)/dist(D, Cc), 6/4)
    f = F(14); f.poly(A, B, Cc); f.seg(Cc, D, 1.4); f.seg(A, D, 1.4); f.seg(A, Ee, 1.2)
    f.dots(A, Ee, D, .5); f.dots(A, D, Cc, .5)
    names(f, A, B, Cc); f.name(D, "D", (0, -1)); f.lab(A, B, "6"); f.lab(A, Cc, "4", -1); f.ctr = None
    f.lab(B, Cc, "5", -1, .3); f.lab(Cc, D, "x", -1, .3)
    it.append((f.svg(), [r"$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}=6:4=3:2$", r"$(5+x):x=3:2$", r"$2(5+x)=3x$"], r"x=10",
               r"AD は ∠A の外角の二等分線"))
    return dict(title="その1　三角形と比",
        point=r"<b>平行線</b>：$\mathrm{AD}:\mathrm{AB}=\mathrm{AE}:\mathrm{AC}=\mathrm{DE}:\mathrm{BC}$。"
              r"<b>角の二等分線</b>（外角も）：$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}$。<br>"
              r"<b>外分</b>：$m:n$ に外分する点は線分の<b>外</b>にあり，$\mathrm{AQ}:\mathrm{QB}=m:n$。",
        lead="次の $x$ や長さを求めよ。", items=it)

# ---------- その2 外心・内心・重心 ----------
def page2():
    it = []
    A, B, Cc = tri_angles(55, 65); O = circumcenter(A, B, Cc)
    ang_ok("2-1", O, B, Cc, 110)
    f = F(200); f.poly(A, B, Cc); f.circle(O, dist(O, A), 1.2); f.seg(O, B, 1.2); f.seg(O, Cc, 1.2); f.dot(O, r=2)
    names(f, A, B, Cc); f.text(add(O, (0, 16/f.s)), "O", 14); f.angmark(A, B, Cc, "55°"); f.angmark(O, B, Cc, "x", .2)
    it.append((f.svg(), [r"中心角は円周角の2倍", r"$x=2\times55^\circ$"], r"x=110^\circ", r"O は △ABC の外心"))
    A, B, Cc = tri_angles(50, 60); O = circumcenter(A, B, Cc)
    ang_ok("2-2a", B, A, O, 20); ang_ok("2-2b", Cc, O, A, 30); ang_ok("2-2", B, O, Cc, 40)
    f = F(165); f.poly(A, B, Cc); f.circle(O, dist(O, A), 1.2)
    for p in (A, B, Cc): f.seg(O, p, 1.2)
    f.dot(O, r=2); names(f, A, B, Cc); f.text(add(O, (0, -14/f.s)), "O", 14)
    f.angmark(B, A, O, "20°", .45); f.angmark(Cc, O, A, "30°", .45); f.angmark(B, O, Cc, "x", .3)
    it.append((f.svg(), [r"$\mathrm{OA}=\mathrm{OB}=\mathrm{OC}$ より，二等辺三角形の底角が等しいから",
                          r"$2(20^\circ+30^\circ+x)=180^\circ$"], r"x=40^\circ", r"O は △ABC の外心"))
    A, B, Cc = tri_angles(70, 60); I = incenter(A, B, Cc)
    ang_ok("2-3", I, B, Cc, 125)
    f = F(200); f.poly(A, B, Cc); f.circle(I, I[1], 1.2); f.seg(I, B, 1.2); f.seg(I, Cc, 1.2); f.dot(I, r=2)
    names(f, A, B, Cc); f.text(add(I, (0, 14/f.s)), "I", 14); f.angmark(I, B, Cc, "125°", .22); f.angmark(A, B, Cc, "x")
    it.append((f.svg(), [r"$\angle\mathrm{IBC}+\angle\mathrm{ICB}=180^\circ-125^\circ=55^\circ$", r"$\angle\mathrm{B}+\angle\mathrm{C}=55^\circ\times2=110^\circ$",
                          r"$x=180^\circ-110^\circ$"], r"x=70^\circ", r"I は △ABC の内心"))
    A, B, Cc = TRI; G = centroid(A, B, Cc); D = lerp(B, Cc, .5)
    ok("2-4", dist(A, G)/dist(G, D)*4, 8)
    f = F(33); f.poly(A, B, Cc); f.seg(A, D, 1.3); f.dot(G, r=2.2); tick(f, B, D); tick(f, D, Cc)
    names(f, A, B, Cc); f.name(D, "D", (0, -1)); f.text(add(G, (12/f.s, 4/f.s)), "G", 14)
    f.ctr = None; f.lab(A, G, "x", -1, .3); f.lab(G, D, "4", -1, .3)
    it.append((f.svg(), [r"重心は中線を $2:1$ に分ける", r"$x:4=2:1$"], r"x=8", r"G は △ABC の重心，D は BC の中点"))
    return dict(title="その2　外心・内心・重心",
        point=r"<b>外心 O</b>：$\mathrm{OA}=\mathrm{OB}=\mathrm{OC}$，$\angle\mathrm{BOC}=2\angle\mathrm{A}$。　"
              r"<b>内心 I</b>：角の二等分線の交点，内接円の中心。<br><b>重心 G</b>：中線の交点，$\mathrm{AG}:\mathrm{GD}=2:1$。",
        lead="次の図で，$x$ を求めよ。", items=it)

# ---------- その3 チェバ・メネラウス ----------
def page3():
    it = []
    pts = ceva(2, 5, 3); A, B, Cc, O, Pp, Q, R = pts
    ok("3-1a", ratio(A, R, B), 5/2); ok("3-1b", ratio(B, Pp, Cc), 3/5); ok("3-1", ratio(Cc, Q, A)*6, 4)
    f = ceva_fig(pts); f.lab(A, R, "5"); f.lab(R, B, "2"); f.lab(B, Pp, "3"); f.lab(Pp, Cc, "5"); f.lab(Cc, Q, "x"); f.lab(Q, A, "6")
    it.append((f.svg(), [r"チェバの定理より $\dfrac{5}{2}\cdot\dfrac{3}{5}\cdot\dfrac{x}{6}=1$", r"$\dfrac{x}{4}=1$"], r"x=4",
               r"AP，BQ，CR は1点 O で交わる"))
    pts = mene(1, 1, 2, 1); A, B, Cc, Pp, Q, R = pts
    ok("3-2", dist(Cc, Pp)/dist(B, Cc)*7, 7)
    f = mene_fig(pts); f.lab(A, R, "3"); f.lab(R, B, "3"); f.lab(A, Q, "6"); f.lab(Q, Cc, "3"); f.lab(B, Cc, "7"); lab_up(f, Cc, Pp, "x")
    it.append((f.svg(), [r"メネラウスの定理より", r"$\dfrac{3}{3}\cdot\dfrac{7+x}{x}\cdot\dfrac{3}{6}=1$", r"$7+x=2x$"], r"x=7",
               r"直線 PR は AB，AC，BC の延長と交わる"))
    pts = ceva(3, 6, 2); A, B, Cc, O, Pp, Q, R = pts
    ok("3-3a", ratio(A, R, B), 2); ok("3-3b", ratio(B, Pp, Cc), 1/3); ok("3-3", ratio(A, Q, Cc), 2/3)
    f = ceva_fig(pts)
    it.append((f.svg(), [r"チェバの定理より $\dfrac{2}{1}\cdot\dfrac{1}{3}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$", r"$\dfrac{\mathrm{CQ}}{\mathrm{QA}}=\dfrac{3}{2}$"],
               r"\mathrm{AQ}:\mathrm{QC}=2:3", r"AP，BQ，CR は1点で交わる。$\mathrm{AR}:\mathrm{RB}=2:1$，$\mathrm{BP}:\mathrm{PC}=1:3$ のとき，$\mathrm{AQ}:\mathrm{QC}$"))
    A, B, Cc = TRI; R = lerp(A, B, 3/5); Pp = lerp(B, Cc, .5); O = inter(A, Pp, Cc, R)
    ok("3-4", ratio(A, O, Pp), 3)
    f = F(33); f.poly(A, B, Cc); f.seg(A, Pp, 1.2); f.seg(Cc, R, 1.2); f.dot(O, r=2); f.dot(Pp, r=2); f.dot(R, r=2)
    names(f, A, B, Cc); f.name(Pp, "P", (0, -1)); f.name(R, "R", (-1, .5)); f.text(add(O, (-12/f.s, -8/f.s)), "O", 13)
    tick(f, B, Pp); tick(f, Pp, Cc)
    it.append((f.svg(), [r"△ABP と直線 RC でメネラウスの定理", r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BC}}{\mathrm{CP}}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$",
                          r"$\dfrac{3}{2}\cdot\dfrac{2}{1}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$ より $\dfrac{\mathrm{PO}}{\mathrm{OA}}=\dfrac{1}{3}$"],
               r"\mathrm{AO}:\mathrm{OP}=3:1", r"$\mathrm{AR}:\mathrm{RB}=3:2$，P は BC の中点。AP と CR の交点 O について，$\mathrm{AO}:\mathrm{OP}$"))
    return dict(title="その3　チェバの定理・メネラウスの定理",
        point=r"どちらも　<span class=nw>$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BP}}{\mathrm{PC}}\cdot\dfrac{\mathrm{CQ}}{\mathrm{QA}}=1$</span>（頂点 → 分点 → 頂点 → … と1周）。<br>"
              r"<b>3本の線が1点で交わる</b> → チェバ。<b>1本の直線が横切る</b> → メネラウス（BP は BC＋CP）。",
        lead="次の $x$ や比を求めよ。", items=it)

# ---------- その4 円 ----------
def page4():
    it = []
    A, B, Cc = C(208), C(332), C(100)
    ang_ok("4-1a", O0, A, B, 124); ang_ok("4-1", Cc, A, B, 62)
    f = F(100); f.circle(O0, 1); f.poly(A, B, Cc); f.seg(O0, A, 1.2); f.seg(O0, B, 1.2); f.dot(O0, r=2)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.text(add(O0, (0, 16/f.s)), "O", 13)
    f.angmark(O0, A, B, "124°", .25); f.angmark(Cc, A, B, "x", .3)
    it.append((f.svg(), [r"円周角は中心角の半分", r"$x=124^\circ\div2$"], r"x=62^\circ", r"O は円の中心"))
    A, B, Cc, D = C(130), C(220), C(340), C(50)
    ang_ok("4-2a", B, A, Cc, 75); ang_ok("4-2b", Cc, A, D, 40); ang_ok("4-2", A, Cc, D, 35)
    f = F(100); f.circle(O0, 1); f.poly(A, B, Cc, D); f.seg(A, Cc, 1.3)
    for p, n in zip((A, B, Cc, D), "ABCD"): f.out(p, n)
    f.angmark(B, A, Cc, "75°", .3); f.angmark(Cc, A, D, "40°", .4); f.angmark(A, Cc, D, "x", .4)
    it.append((f.svg(), [r"四角形 ABCD は円に内接するから", r"$\angle\mathrm{D}=180^\circ-75^\circ=105^\circ$",
                          r"△ACD で $x=180^\circ-(105^\circ+40^\circ)$"], r"x=35^\circ", r"四角形 ABCD は円に内接する"))
    d = 1/math.sin(math.radians(25)); Pp = P(d, 0); A, B = C(65), C(-65)
    ang_ok("4-3a", Pp, A, B, 50); ang_ok("4-3", A, Pp, B, 65)
    f = F(62); f.circle(O0, 1); f.seg(Pp, A); f.seg(Pp, B); f.seg(A, B, 1.3); f.seg(O0, A, 1.1); f.seg(O0, B, 1.1); f.dot(O0, r=2)
    f.right(A, O0, Pp); f.right(B, O0, Pp)
    f.out(A, "A"); f.out(B, "B"); f.name(Pp, "P", (1, 0)); f.text(add(O0, (-14/f.s, 4/f.s)), "O", 13)
    f.angmark(Pp, A, B, "50°", .45); f.angmark(A, Pp, B, "x", .25)
    it.append((f.svg(), [r"接線の長さは等しいので $\mathrm{PA}=\mathrm{PB}$", r"△PAB は二等辺三角形", r"$x=(180^\circ-50^\circ)\div2$"],
               r"x=65^\circ", r"PA，PB は円 O の接線，A，B は接点。$\angle\mathrm{PAB}$"))
    f, A, B, Cc, I, L, M, N = incircle_fig(12, 8, 10, 15)
    ok("4-4", dist(B, L), 7)
    f.arc(A, B, "10", 1, .32); f.arc(Cc, A, "8", 1, .32); f.arc(B, Cc, "12", 1, .6)
    it.append((f.svg(), [r"$\mathrm{BL}=\mathrm{BN}=x$ とすると", r"$\mathrm{AN}=\mathrm{AM}=10-x$，$\mathrm{CL}=\mathrm{CM}=12-x$",
                          r"$\mathrm{AC}$ について $(10-x)+(12-x)=8$", r"$22-2x=8$"], r"\mathrm{BL}=7",
               r"円 O は △ABC の内接円，L，M，N は接点。BL の長さ"))
    return dict(title="その4　円の性質",
        point=r"<b>円周角</b>＝中心角の半分。<b>円に内接する四角形</b>：向かい合う角の和は $180^\circ$。<br>"
              r"<b>接線の長さ</b>：円の外の1点から引いた2本の接線の長さは等しい（内接円でも使う）。",
        lead="次の図で，$x$ や長さを求めよ。", items=it)

def page_html(i, Pg):
    cells = ""
    for k, item in enumerate(Pg["items"]):
        fig, steps, a = item[:3]; extra = item[3] if len(item) > 3 else ""
        sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if E.ANS else ''
        cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{extra}</div><div class="fig">{fig}</div>{sol}'
                  f'<div class="ans">答　<span class="v">{"$"+a+"$" if E.ANS else ""}</span></div></div>')
    t = f'数学A 図形の性質 ここまでの復習　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if E.ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div><div class="lead">{Pg["lead"]}</div>'
            f'<div class="grid">{cells}</div><div class="foot">-{i+1}-</div></div>')

def doc(pages): return texdoc(E.CSS + '.sol>div{margin:1.6mm 0}', re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), "".join(page_html(i, Pg) for i, Pg in enumerate(pages))))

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
