"""高1 数学A 図形の性質「三角形の外心・内心・重心」。12/8（火）の授業。
A4 縦・4ページ（その1〜その4・各4問）。各ページの上にポイント。図は座標から描き、答えは図の座標で確かめる。
問題 pdf/k1_sankaku_shin_1.pdf と、赤で答え・途中式を書きこんだ pdf/k1_sankaku_shin_1_ans.pdf。
  cd tools && python3 k1_sankaku_shin_1.py
その1 外心／その2 内心／その3 重心／その4 まとめ（どの点かを見分ける）。
図の部品は k1_zukei_teiki_1（Z）と k1_en_seishitsu_1（E の F・紙面）を使う。
"""
import re
from playwright.sync_api import sync_playwright
import k1_zukei_teiki_1 as Z
import k1_en_seishitsu_1 as E
from k1_zukei_teiki_1 import P, add, sub, mul, lerp, dist, unit, angle_at, tri_angles, circumcenter, incenter, ok
from k1_en_seishitsu_1 import F
from texlib import tex, doc as texdoc

NAME = "k1_sankaku_shin_1"

def ang_ok(name, V, A, B, want): ok(name, angle_at(V, A, B), want, 1e-6)
def names(f, A, B, C):
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.5)); f.name(C, "C", (1, -.5))
def tick(f, a, b, n=1):
    """線分 ab の真ん中に「等しい」の印（n 本）。"""
    m = lerp(a, b, .5); u = unit(sub(b, a)); nv = (-u[1], u[0]); k = 5/f.s
    for i in range(n):
        c = add(m, mul(u, (i - (n-1)/2)*4/f.s)); f.seg(add(c, mul(nv, k)), add(c, mul(nv, -k)), 1.2)
def centroid(A, B, C): return P((A[0]+B[0]+C[0])/3, (A[1]+B[1]+C[1])/3)

# ---------- その1 外心 ----------
def page1():
    it = []
    A, B, C = tri_angles(68, 60); O = circumcenter(A, B, C)
    ang_ok("1-1a", B, O, C, 22); ang_ok("1-1b", C, O, A, 30); ang_ok("1-1", A, B, O, 38)
    f = F(200); f.poly(A, B, C); f.circle(O, dist(O, A), 1.2); f.seg(O, A, 1.2); f.seg(O, B, 1.2); f.seg(O, C, 1.2); f.dot(O, r=2)
    names(f, A, B, C); f.text(add(O, (0, -16/f.s)), "O", 14)
    f.angmark(B, O, C, "22°"); f.angmark(C, O, A, "30°"); f.angmark(A, B, O, "x")
    it.append((f.svg(), [r"$\mathrm{OA}=\mathrm{OB}=\mathrm{OC}$ だから", r"$\angle\mathrm{OAB}=\angle\mathrm{OBA}=x$ などの二等辺三角形が3つ",
                          r"$2(x+22^\circ+30^\circ)=180^\circ$"], r"x=38^\circ"))
    A, B, C = tri_angles(55, 65); O = circumcenter(A, B, C)
    ang_ok("1-2", O, B, C, 110)
    f = F(200); f.poly(A, B, C); f.circle(O, dist(O, A), 1.2); f.seg(O, B, 1.2); f.seg(O, C, 1.2); f.dot(O, r=2)
    names(f, A, B, C); f.text(add(O, (0, 16/f.s)), "O", 14)
    f.angmark(A, B, C, "55°"); f.angmark(O, B, C, "x", .3)
    it.append((f.svg(), [r"O は外接円の中心だから，$\angle\mathrm{BOC}$ は", r"弧 BC に対する中心角で，円周角 $\angle\mathrm{A}$ の $2$ 倍",
                          r"$x=2\times 55^\circ$"], r"x=110^\circ"))
    A, B, C = tri_angles(70, 60); O = circumcenter(A, B, C)
    ang_ok("1-3a", O, B, C, 140); ang_ok("1-3", C, O, B, 20)
    f = F(200); f.poly(A, B, C); f.circle(O, dist(O, A), 1.2); f.seg(O, B, 1.2); f.seg(O, C, 1.2); f.dot(O, r=2)
    names(f, A, B, C); f.text(add(O, (0, 16/f.s)), "O", 14)
    f.angmark(O, B, C, "140°", .25); f.angmark(C, O, B, "x", .5)
    it.append((f.svg(), [r"$\mathrm{OB}=\mathrm{OC}$ だから $\triangle\mathrm{OBC}$ は二等辺三角形", r"$x=(180^\circ-140^\circ)\div 2$"], r"x=20^\circ"))
    A, B, C = tri_angles(90, 50); O = circumcenter(A, B, C)
    ok("1-4 Oは中点", dist(O, lerp(B, C, .5)), 0); ok("1-4", dist(O, A)/dist(B, C)*10, 5)
    f = F(200); f.poly(A, B, C); f.circle(O, dist(O, A), 1.2); f.seg(O, A, 1.2); f.dot(O, r=2); f.right(A, B, C, .25)
    names(f, A, B, C); f.name(O, "O", (.8, -1)); f.arc(C, B, "10", 1, .9); f.lab(O, A, "x", -1, .25)
    it.append((f.svg(), [r"直角三角形の外心 O は斜辺 BC の中点", r"外接円の半径だから $\mathrm{OA}=\mathrm{OB}=\mathrm{OC}$", r"$x=10\div 2$"], r"x=5",
               r"$\angle\mathrm{A}=90^\circ$，$\mathrm{BC}=10$"))
    return dict(title="その1　外心",
        point=r"<b>外心</b> O：3辺の<b>垂直二等分線</b>の交点。3つの頂点を通る<b>外接円</b>の中心で <span class=nw>$\mathrm{OA}=\mathrm{OB}=\mathrm{OC}$</span> → 二等辺三角形ができる。<br>"
              r"$\angle\mathrm{BOC}=2\angle\mathrm{A}$（中心角）。直角三角形の外心は<b>斜辺の中点</b>。",
        lead="次の図で，点 O は $\\triangle\\mathrm{ABC}$ の外心である。$x$ を求めよ。", items=it)

# ---------- その2 内心 ----------
def page2():
    it = []
    A, B, C = tri_angles(70, 60); I = incenter(A, B, C)
    ang_ok("2-1a", B, I, C, 30); ang_ok("2-1b", C, B, I, 25); ang_ok("2-1", A, B, I, 35)
    f = F(200); f.poly(A, B, C); f.circle(I, I[1], 1.2); f.seg(I, A, 1.2); f.seg(I, B, 1.2); f.seg(I, C, 1.2); f.dot(I, r=2)
    names(f, A, B, C); f.text(add(I, (10/f.s, 12/f.s)), "I", 14)
    f.angmark(B, I, C, "30°"); f.angmark(C, B, I, "25°"); f.angmark(A, B, I, "x")
    it.append((f.svg(), [r"I は角の二等分線の交点だから", r"$\angle\mathrm{IBA}=30^\circ,\ \angle\mathrm{ICA}=25^\circ,\ \angle\mathrm{IAC}=x$",
                          r"$2(x+30^\circ+25^\circ)=180^\circ$"], r"x=35^\circ"))
    A, B, C = tri_angles(70, 50); I = incenter(A, B, C)
    ang_ok("2-2", I, B, C, 125)
    f = F(200); f.poly(A, B, C); f.circle(I, I[1], 1.2); f.seg(I, B, 1.2); f.seg(I, C, 1.2); f.dot(I, r=2)
    names(f, A, B, C); f.text(add(I, (0, 14/f.s)), "I", 14)
    f.angmark(A, B, C, "70°"); f.angmark(I, B, C, "x", .22)
    it.append((f.svg(), [r"$\angle\mathrm{B}+\angle\mathrm{C}=180^\circ-70^\circ=110^\circ$", r"$\angle\mathrm{IBC}+\angle\mathrm{ICB}=110^\circ\div 2=55^\circ$",
                          r"$x=180^\circ-55^\circ$"], r"x=125^\circ"))
    A, B, C = tri_angles(80, 55); I = incenter(A, B, C)
    ang_ok("2-3a", I, B, C, 130); ang_ok("2-3", A, B, C, 80)
    f = F(200); f.poly(A, B, C); f.circle(I, I[1], 1.2); f.seg(I, B, 1.2); f.seg(I, C, 1.2); f.dot(I, r=2)
    names(f, A, B, C); f.text(add(I, (13/f.s, 2/f.s)), "I", 14)
    f.angmark(I, B, C, "130°", .22); f.angmark(A, B, C, "x", .5)
    it.append((f.svg(), [r"$\angle\mathrm{IBC}+\angle\mathrm{ICB}=180^\circ-130^\circ=50^\circ$", r"$\angle\mathrm{B}+\angle\mathrm{C}=50^\circ\times 2=100^\circ$",
                          r"$x=180^\circ-100^\circ$"], r"x=80^\circ"))
    A, B, C = tri_angles(68, 64); I = incenter(A, B, C)
    ang_ok("2-4a", C, A, B, 48); ang_ok("2-4", I, B, C, 124)
    f = F(200); f.poly(A, B, C); f.circle(I, I[1], 1.2); f.seg(I, B, 1.2); f.seg(I, C, 1.2); f.dot(I, r=2)
    names(f, A, B, C); f.text(add(I, (0, 14/f.s)), "I", 14)
    f.angmark(B, A, C, "64°"); f.angmark(C, A, B, "48°"); f.angmark(I, B, C, "x", .22)
    it.append((f.svg(), [r"$\angle\mathrm{IBC}=64^\circ\div 2=32^\circ$", r"$\angle\mathrm{ICB}=48^\circ\div 2=24^\circ$",
                          r"$x=180^\circ-(32^\circ+24^\circ)$"], r"x=124^\circ"))
    return dict(title="その2　内心",
        point=r"<b>内心</b> I：3つの<b>角の二等分線</b>の交点。3つの辺に接する<b>内接円</b>の中心。$\angle\mathrm{IBA}=\angle\mathrm{IBC}$ のように，I と頂点を結ぶ線は角を半分にする。<br>"
              r"角の大きさの和は $180^\circ$ → 半分ずつの和は $90^\circ$。",
        lead="次の図で，点 I は $\\triangle\\mathrm{ABC}$ の内心である。$x$ を求めよ。", items=it)

# ---------- その3 重心 ----------
TRI = (P(2.1, 5), P(0, 0), P(6, 0))
def page3():
    it = []; A, B, C = TRI; G = centroid(A, B, C)
    D = lerp(B, C, .5); ok("3-1", dist(G, D)/dist(A, G)*8, 4)
    f = F(33); f.poly(A, B, C); f.seg(A, D, 1.3); f.dot(G, r=2.2); tick(f, B, D); tick(f, D, C)
    names(f, A, B, C); f.name(D, "D", (0, -1)); f.text(add(G, (12/f.s, 4/f.s)), "G", 14)
    f.lab(A, G, "8", -1, .3); f.lab(G, D, "x", -1, .3)
    it.append((f.svg(), [r"重心は中線を $2:1$ に分ける", r"$\mathrm{AG}:\mathrm{GD}=2:1$", r"$x=8\div 2$"], r"x=4", r"AD は中線（D は BC の中点）"))
    ok("3-2", dist(A, D)/dist(G, D)*3, 9)
    f = F(33); f.poly(A, B, C); f.seg(A, D, 1.3); f.dot(G, r=2.2); tick(f, B, D); tick(f, D, C)
    names(f, A, B, C); f.name(D, "D", (0, -1)); f.text(add(G, (12/f.s, 4/f.s)), "G", 14)
    f.lab(G, D, "3", -1, .3); f.ctr = None; f.arc(A, D, "x", 1, .3)
    it.append((f.svg(), [r"$\mathrm{AG}:\mathrm{GD}=2:1$ だから $\mathrm{AG}=3\times 2=6$", r"$x=6+3$"], r"x=9", r"AD は中線（D は BC の中点）"))
    Ee = lerp(A, C, .5); ok("3-3", dist(B, G)/dist(B, Ee)*12, 8)
    f = F(33); f.poly(A, B, C); f.seg(B, Ee, 1.3); f.dot(G, r=2.2); tick(f, A, Ee, 2); tick(f, Ee, C, 2)
    names(f, A, B, C); f.name(Ee, "E", (1, .4)); f.text(add(G, (2/f.s, 14/f.s)), "G", 14)
    f.ctr = None; f.arc(Ee, B, "12", 1, .35); f.lab(B, G, "x", -1, .3)
    it.append((f.svg(), [r"BE は中線で，$\mathrm{BG}:\mathrm{GE}=2:1$", r"$x=12\times\dfrac{2}{3}$"], r"x=8", r"BE は中線（E は AC の中点）"))
    Ee, Fp = lerp(A, B, 2/3), lerp(A, C, 2/3)
    ok("3-4 EFはGを通る", Ee[1], G[1]); ok("3-4", dist(Ee, Fp)/dist(B, C)*15, 10)
    f = F(33); f.poly(A, B, C); f.seg(A, D, 1.3); f.seg(Ee, Fp, 1.3); f.par(Ee, Fp, .25); f.par(B, C, .25); f.dot(G, r=2.2)
    tick(f, B, D); tick(f, D, C)
    names(f, A, B, C); f.name(D, "D", (0, -1)); f.name(Ee, "E", (-1, .2)); f.name(Fp, "F", (1, .2)); f.text(add(G, (10/f.s, -12/f.s)), "G", 14)
    f.arc(C, B, "15", 1, .9); f.ctr = None; f.lab(Ee, Fp, "x", 1, .3)
    it.append((f.svg(), [r"$\mathrm{AG}:\mathrm{AD}=2:3$，$\mathrm{EF}\parallel\mathrm{BC}$ より", r"$\mathrm{EF}:\mathrm{BC}=2:3$", r"$x=15\times\dfrac{2}{3}$"], r"x=10",
               r"G は重心，$\mathrm{EF}\parallel\mathrm{BC}$"))
    return dict(title="その3　重心",
        point=r"<b>重心</b> G：3本の<b>中線</b>（頂点と向かいの辺の中点を結ぶ線）の交点。<br>"
              r"重心は中線を<b>頂点の側から $2:1$</b> に分ける（$\mathrm{AG}:\mathrm{GD}=2:1$，$\mathrm{AG}$ は中線全体の $\dfrac{2}{3}$）。",
        lead="次の図で，点 G は $\\triangle\\mathrm{ABC}$ の重心である。$x$ を求めよ。", items=it)

# ---------- その4 まとめ ----------
def page4():
    it = []
    A, B, C = tri_angles(60, 55); O = circumcenter(A, B, C)
    ang_ok("4-1a", A, B, O, 25); ang_ok("4-1b", A, O, C, 35); ang_ok("4-1", O, B, C, 120)
    f = F(200); f.poly(A, B, C); f.circle(O, dist(O, A), 1.2); f.seg(O, A, 1.2); f.seg(O, B, 1.2); f.seg(O, C, 1.2); f.dot(O, r=2)
    names(f, A, B, C); f.text(add(O, (0, -16/f.s)), "O", 14)
    f.angmark(A, B, O, "25°", .5); f.angmark(A, O, C, "35°", .7); f.angmark(O, B, C, "x", .25)
    it.append((f.svg(), [r"$\angle\mathrm{A}=25^\circ+35^\circ=60^\circ$", r"中心角だから $x=2\times 60^\circ$"], r"x=120^\circ", r"O は外心"))
    A, B, C = tri_angles(56, 60); I = incenter(A, B, C)
    ang_ok("4-2a", A, I, C, 28); ang_ok("4-2b", C, B, I, 32); ang_ok("4-2", B, A, I, 30)
    f = F(200); f.poly(A, B, C); f.circle(I, I[1], 1.2); f.seg(I, A, 1.2); f.seg(I, B, 1.2); f.seg(I, C, 1.2); f.dot(I, r=2)
    names(f, A, B, C); f.text(add(I, (10/f.s, 12/f.s)), "I", 14)
    f.angmark(A, I, C, "28°", .6); f.angmark(C, B, I, "32°"); f.angmark(B, A, I, "x")
    it.append((f.svg(), [r"$\angle\mathrm{IAB}=28^\circ,\ \angle\mathrm{ICA}=32^\circ,\ \angle\mathrm{IBC}=x$", r"$2(28^\circ+32^\circ+x)=180^\circ$"],
               r"x=30^\circ", r"I は内心"))
    A, B, C = TRI; G = centroid(A, B, C); D = lerp(B, C, .5)
    ok("4-3", dist(A, G)/dist(A, D)*15, 10)
    f = F(33); f.poly(A, B, C); f.seg(A, D, 1.3); f.dot(G, r=2.2); tick(f, B, D); tick(f, D, C)
    names(f, A, B, C); f.name(D, "D", (0, -1)); f.text(add(G, (12/f.s, 4/f.s)), "G", 14)
    f.ctr = None; f.arc(A, D, "15", 1, .3); f.lab(A, G, "x", -1, .3)
    it.append((f.svg(), [r"$\mathrm{AG}:\mathrm{GD}=2:1$", r"$x=15\times\dfrac{2}{3}$"], r"x=10", r"G は重心，D は BC の中点"))
    A, B, C = tri_angles(90, 50); D = lerp(B, C, .5); G = centroid(A, B, C)
    ok("4-4 Dは外心", dist(D, A), dist(D, B)); ok("4-4", dist(A, G)/dist(B, C)*18, 6)
    f = F(200); f.poly(A, B, C); f.circle(D, dist(D, A), 1.2); f.seg(A, D, 1.2); f.dot(G, r=2.2); f.right(A, B, C, .25); tick(f, B, D); tick(f, D, C)
    names(f, A, B, C); f.name(D, "D", (0, -1)); f.text(add(G, (12/f.s, 4/f.s)), "G", 14)
    f.arc(C, B, "18", 1, .9); f.ctr = None; f.lab(A, G, "x", 1, .25)
    it.append((f.svg(), [r"D は斜辺の中点だから外心で $\mathrm{AD}=\mathrm{BD}=9$", r"G は重心だから $x=9\times\dfrac{2}{3}$"], r"x=6",
               r"$\angle\mathrm{A}=90^\circ$，$\mathrm{BC}=18$，G は重心"))
    return dict(title="その4　まとめ（どの点？）",
        point=r"<b>外心</b>＝垂直二等分線の交点（等しい長さ → 二等辺三角形）　<b>内心</b>＝角の二等分線の交点（角を半分に）<br>"
              r"<b>重心</b>＝中線の交点（$2:1$）。まず「どの点か」を確かめてから，その点の性質を使う。",
        lead="次の図で，$x$ を求めよ。", items=it)

def page_html(i, Pg):
    cells = ""
    for k, item in enumerate(Pg["items"]):
        fig, steps, a = item[:3]; extra = item[3] if len(item) > 3 else ""
        sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if E.ANS else ''
        cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{extra}</div><div class="fig">{fig}</div>{sol}'
                  f'<div class="ans">答　<span class="v">{"$"+a+"$" if E.ANS else ""}</span></div></div>')
    t = f'数学A 図形の性質　三角形の外心・内心・重心　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if E.ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div><div class="lead">{Pg["lead"]}</div>'
            f'<div class="grid">{cells}</div><div class="foot">-{i+1}-</div></div>')

def doc(pages): return texdoc(E.CSS, re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), "".join(page_html(i, Pg) for i, Pg in enumerate(pages))))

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
