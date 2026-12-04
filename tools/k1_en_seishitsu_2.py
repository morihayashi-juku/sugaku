"""高1 数学A 図形の性質「円の性質」第2回（第1回 k1_en_seishitsu_1.py の別パターン・同じ並びで数と図を変えた）。
A4 縦・4ページ（その1〜その4・各4問）。問題 pdf/k1_en_seishitsu_2.pdf と、赤で書きこんだ pdf/k1_en_seishitsu_2_ans.pdf。
  cd tools && python3 k1_en_seishitsu_2.py
部品（C・F・ang_ok・tangent_fig・紙面）は k1_en_seishitsu_1（E）を使う。答えは図の座標で確かめる。
"""
import math
from playwright.sync_api import sync_playwright
import k1_zukei_teiki_1 as Z
import k1_en_seishitsu_1 as E
from k1_zukei_teiki_1 import P, add, sub, mul, lerp, dist, unit, angle_at, ok
from k1_en_seishitsu_1 import C, F, ang_ok, tangent_fig

NAME = "k1_en_seishitsu_2"
O = P(0, 0)

def page1():
    it = []; p = E.page1()
    A, B, Pp = C(205), C(335), C(80)
    ang_ok("1-1 中心角", O, A, B, 130); ang_ok("1-1", Pp, A, B, 65)
    f = F(105); f.circle(O, 1); f.seg(O, A, 1.2); f.seg(O, B, 1.2); f.seg(Pp, A); f.seg(Pp, B); f.dot(O, r=2)
    f.out(A, "A"); f.out(B, "B"); f.out(Pp, "P"); f.text(add(O, (0, 16/f.s)), "O", 14)
    f.angmark(O, A, B, "130°", .3); f.angmark(Pp, A, B, "x")
    it.append((f.svg(), [r"$x$ は弧 AB に対する円周角", r"$x=\dfrac{1}{2}\times 130^\circ$"], r"x=65^\circ"))
    A, B, Cc = C(218), C(322), C(100)
    ang_ok("1-2", Cc, A, B, 52); ang_ok("1-2 中心角", O, A, B, 104)
    f = F(105); f.circle(O, 1); f.seg(O, A, 1.2); f.seg(O, B, 1.2); f.seg(Cc, A); f.seg(Cc, B); f.dot(O, r=2)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.text(add(O, (0, 16/f.s)), "O", 14)
    f.angmark(Cc, A, B, "52°"); f.angmark(O, A, B, "x", .3)
    it.append((f.svg(), [r"中心角は円周角の $2$ 倍", r"$x=2\times 52^\circ$"], r"x=104^\circ"))
    A, B, Cc, D = C(242), C(298), C(40), C(150)
    ang_ok("1-3a", Cc, A, B, 28); ang_ok("1-3b", D, A, B, 28)
    f = F(105); f.circle(O, 1); f.seg(Cc, A); f.seg(Cc, B); f.seg(D, A); f.seg(D, B)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D")
    f.angmark(Cc, A, B, "28°"); f.angmark(D, A, B, "x")
    it.append((f.svg(), [r"同じ弧 AB に対する円周角は等しい", r"$x=\angle\mathrm{ACB}$"], r"x=28^\circ"))
    A, B, Cc = C(180), C(0), C(70)
    ang_ok("1-4a", A, Cc, B, 35); ang_ok("1-4 直角", Cc, A, B, 90); ang_ok("1-4", B, A, Cc, 55)
    f = F(105); f.circle(O, 1); f.seg(A, B); f.seg(A, Cc); f.seg(Cc, B); f.dot(O, r=2)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.text(add(O, (0, -16/f.s)), "O", 14)
    f.angmark(A, B, Cc, "35°", .5); f.angmark(B, A, Cc, "x", .4)
    it.append((f.svg(), [r"AB は直径だから $\angle\mathrm{ACB}=90^\circ$", r"$x=180^\circ-(90^\circ+35^\circ)$"], r"x=55^\circ",
               r"AB は円 O の直径"))
    p["items"] = it; return p

def scale_to(B, Cc, dirdeg, want, lo, hi):
    for _ in range(80):
        m = (lo+hi)/2
        if angle_at(C(dirdeg, m), B, Cc) > want: lo = m
        else: hi = m
    return C(dirdeg, (lo+hi)/2)

def inter(p1, p2, p3, p4):
    d = (p1[0]-p2[0])*(p3[1]-p4[1]) - (p1[1]-p2[1])*(p3[0]-p4[0])
    t = ((p1[0]-p3[0])*(p3[1]-p4[1]) - (p1[1]-p3[1])*(p3[0]-p4[0])) / d
    return lerp(p1, p2, t)

def page2():
    it = []; p = E.page2()
    A, B, Cc, D = C(150), C(234), C(306), C(45)
    ang_ok("2-1a", A, B, Cc, 36); ang_ok("2-1b", D, B, Cc, 36)
    f = F(105); f.seg(A, B); f.seg(A, Cc); f.seg(D, B); f.seg(D, Cc); f.seg(B, Cc)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D")
    f.angmark(A, B, Cc, "36°"); f.angmark(D, B, Cc, "36°")
    it.append((f.svg(), [r"A，D は BC について同じ側にあり", r"$\angle\mathrm{BAC}=\angle\mathrm{BDC}=36^\circ$"], r"\text{ある}"))
    A, B, Cc = C(140), C(223), C(317); D = scale_to(B, Cc, 42, 41, 1.0, 2.0)
    ang_ok("2-2a", A, B, Cc, 47); ok("2-2b", angle_at(D, B, Cc), 41, 1e-4)
    f = F(95); f.seg(A, B); f.seg(A, Cc); f.seg(D, B); f.seg(D, Cc); f.seg(B, Cc)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D")
    f.angmark(A, B, Cc, "47°"); f.angmark(D, B, Cc, "41°")
    it.append((f.svg(), [r"$\angle\mathrm{BAC}=47^\circ,\ \angle\mathrm{BDC}=41^\circ$", r"等しくないので1つの円周上にない"], r"\text{ない}"))
    A, B, Cc, D = C(220), C(320), C(70), C(150)
    ang_ok("2-3a", A, Cc, B, 55); ang_ok("2-3b", B, A, Cc, 75); ang_ok("2-3c", D, A, B, 50)
    f = F(105); f.poly(A, B, Cc); f.seg(D, A); f.seg(D, B)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D")
    f.angmark(A, Cc, B, "55°", .35); f.angmark(B, A, Cc, "75°", .3); f.angmark(D, A, B, "50°")
    it.append((f.svg(), [r"$\angle\mathrm{ACB}=180^\circ-(55^\circ+75^\circ)=50^\circ$", r"C，D は AB について同じ側にあり",
                          r"$\angle\mathrm{ACB}=\angle\mathrm{ADB}=50^\circ$"], r"\text{ある}"))
    A, B, Cc, D = C(150), C(270), C(350), C(90)
    Ep = inter(A, Cc, B, D)
    ang_ok("2-4a", A, B, Cc, 40); ang_ok("2-4b", Cc, A, D, 30); ang_ok("2-4c", Ep, D, Cc, 110); ang_ok("2-4d", D, B, Cc, 40)
    f = F(105); f.poly(A, B, Cc, D); f.seg(A, Cc, 1.3); f.seg(B, D, 1.3)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.out(D, "D"); f.name(Ep, "E", (-.6, -1.2))
    f.angmark(A, B, Cc, "40°", .5); f.angmark(Cc, A, D, "30°", .5); f.angmark(Ep, D, Cc, "110°", .22)
    it.append((f.svg(), [r"$\triangle\mathrm{EDC}$ で", r"$\angle\mathrm{BDC}=180^\circ-(110^\circ+30^\circ)=40^\circ$",
                          r"$\angle\mathrm{BAC}=\angle\mathrm{BDC}=40^\circ$"], r"\text{ある}", r"E は AC と BD の交点"))
    p["items"] = it; return p

def page3():
    it = []; p = E.page3()
    A, B, Cc, D = C(270), C(195), C(95), C(345)
    ang_ok("3-1a", A, B, D, 105); ang_ok("3-1", Cc, B, D, 75)
    f = F(105); f.circle(O, 1); f.poly(A, B, Cc, D)
    for q, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")): f.out(q, n)
    f.angmark(A, B, D, "105°", .3); f.angmark(Cc, B, D, "x", .3)
    it.append((f.svg(), [r"向かい合う角の和は $180^\circ$", r"$x=180^\circ-105^\circ$"], r"x=75^\circ"))
    A, B, Cc, D = C(125), C(220), C(300), C(30); Ep = add(Cc, mul(unit(sub(Cc, B)), .75))
    ang_ok("3-2a", A, B, D, 85); ang_ok("3-2", Cc, D, Ep, 85)
    f = F(105); f.circle(O, 1); f.poly(A, B, Cc, D); f.seg(Cc, Ep)
    for q, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")): f.out(q, n)
    f.name(Ep, "E", (1, -.4))
    f.angmark(A, B, D, "85°", .3); f.angmark(Cc, D, Ep, "x", .3)
    it.append((f.svg(), [r"外角 $\angle\mathrm{DCE}$ は，となりの内角の", r"向かいの角 $\angle\mathrm{A}$ に等しい"], r"x=85^\circ",
               r"E は BC の延長上の点"))
    A, B, Cc, D = C(200), C(310), C(350), C(90)
    ang_ok("3-3a", A, B, D, 70); ang_ok("3-3b", B, A, Cc, 105); ang_ok("3-3x", Cc, B, D, 110); ang_ok("3-3y", D, A, Cc, 75)
    f = F(105); f.circle(O, 1); f.poly(A, B, Cc, D)
    for q, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")): f.out(q, n)
    f.angmark(A, B, D, "70°", .3); f.angmark(B, A, Cc, "105°", .3); f.angmark(Cc, B, D, "x", .3); f.angmark(D, A, Cc, "y", .3)
    it.append((f.svg(), [r"$x=180^\circ-70^\circ=110^\circ$", r"$y=180^\circ-105^\circ=75^\circ$"], r"x=110^\circ,\ y=75^\circ"))
    A, B, Cc, D = C(90), C(210), C(270), C(330)
    ang_ok("3-4a", O, B, D, 120); ang_ok("3-4b", A, B, D, 60); ang_ok("3-4", Cc, B, D, 120)
    f = F(105); f.circle(O, 1); f.poly(A, B, Cc, D); f.seg(O, B, 1.2); f.seg(O, D, 1.2); f.dot(O, r=2)
    for q, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")): f.out(q, n)
    f.text(add(O, (0, 16/f.s)), "O", 14)
    f.angmark(O, B, D, "120°", .25); f.angmark(Cc, B, D, "x", .22)
    it.append((f.svg(), [r"$\angle\mathrm{BAD}=\dfrac{1}{2}\times 120^\circ=60^\circ$", r"$x=180^\circ-60^\circ$"], r"x=120^\circ",
               r"O は円の中心"))
    p["items"] = it; return p

def page4():
    it = []; p = E.page4()
    f, O_, Pp, A, B = tangent_fig(25, 82)
    ang_ok("4-1 接線", A, O_, Pp, 90); ang_ok("4-1a", A, Pp, B, 65); ang_ok("4-1", Pp, A, B, 50); ok("4-1 PA=PB", dist(Pp, A), dist(Pp, B))
    f.seg(A, B); f.name(A, "A", (-.2, 1)); f.name(B, "B", (-.2, -1)); f.name(Pp, "P", (0, 1))
    f.angmark(A, Pp, B, "65°", .3); f.angmark(Pp, A, B, "x", .5)
    it.append((f.svg(), [r"接線の長さは等しいから $\mathrm{PA}=\mathrm{PB}$", r"$\triangle\mathrm{PAB}$ は二等辺三角形で $\angle\mathrm{PBA}=65^\circ$",
                          r"$x=180^\circ-65^\circ\times 2$"], r"x=50^\circ", r"PA，PB は円 O の接線。$\angle\mathrm{APB}=x$"))
    f, O_, Pp, A, B = tangent_fig(27, 66)
    ang_ok("4-2a", Pp, A, B, 54); ang_ok("4-2", B, Pp, A, 63)
    f.seg(A, B); f.name(A, "A", (-.2, 1)); f.name(B, "B", (-.2, -1)); f.name(Pp, "P", (0, 1))
    f.angmark(Pp, A, B, "54°", .5); f.angmark(B, Pp, A, "x", .4)
    it.append((f.svg(), [r"$\mathrm{PA}=\mathrm{PB}$ だから $\triangle\mathrm{PAB}$ は二等辺三角形", r"$x=(180^\circ-54^\circ)\div 2$"],
               r"x=63^\circ", r"PA，PB は円 O の接線。$\angle\mathrm{PBA}=x$"))
    f, O_, Pp, A, B = tangent_fig(math.degrees(math.asin(5/13)), 11, 5)
    ok("4-3 OP", dist(O_, Pp), 13); ok("4-3", dist(Pp, A), 12)
    f.seg(O_, A, 1.3, dash=True); f.seg(O_, Pp, 1.3, dash=True); f.dot(Pp, r=2.6); f.dot(A, r=2.6); f.dot(B, r=2.6)
    f.name(A, "A", (-.2, 1)); f.name(B, "B", (-.2, -1)); f.name(Pp, "P", (-1, .5))
    f.lab(O_, A, "5", -1, .3); f.lab(Pp, O_, "13", -1, .3)
    it.append((f.svg(), [r"接線は接点を通る半径に垂直だから $\angle\mathrm{OAP}=90^\circ$", r"三平方の定理より $\mathrm{PA}^2=13^2-5^2=144$", r"$\mathrm{PA}>0$ より"],
               r"12", r"半径 $5$ の円 O と外の点 P。$\mathrm{OP}=13$ のとき，P から円 O に引いた接線の長さ PA"))
    f, O_, Pp, A, B = tangent_fig(math.degrees(math.asin(8/17)), 8.5, 8)
    ok("4-4 PA", dist(Pp, A), 15); ok("4-4", dist(O_, Pp), 17)
    f.seg(O_, A, 1.3, dash=True); f.seg(O_, Pp, 1.3, dash=True); f.dot(Pp, r=2.6); f.dot(A, r=2.6); f.dot(B, r=2.6)
    f.name(A, "A", (-.2, 1)); f.name(B, "B", (-.2, -1)); f.name(Pp, "P", (-1, .5))
    f.lab(O_, A, "8", -1, .3); f.lab(Pp, A, "15", 1, .3)
    it.append((f.svg(), [r"$\angle\mathrm{OAP}=90^\circ$（接線は半径に垂直）", r"三平方の定理より $\mathrm{OP}^2=8^2+15^2=289$", r"$\mathrm{OP}>0$ より"],
               r"17", r"半径 $8$ の円 O に，外の点 P から引いた接線の長さ PA が $15$ のとき，OP の長さ"))
    p["items"] = it; return p

if __name__ == "__main__":
    bad = 0
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page()
        for ans, name in [(False, NAME), (True, NAME + "_ans")]:
            E.ANS = ans; Z.CHK.clear()
            pages = [page1(), page2(), page3(), page4()]
            for pp in pages: pp["title"] = pp["title"].replace("その", "第2回 その")
            pg.set_content(E.doc(pages)); pg.wait_for_timeout(400); pg.evaluate("document.fonts.ready")
            over = pg.evaluate("""()=>[...document.querySelectorAll('.cell,.page')].filter(e=>e.scrollHeight>e.clientHeight+1).map(e=>e.textContent.slice(0,25))""")
            if over: bad += 1; print("!! はみ出し", name, over)
            pg.pdf(path=str(Z.OUT / f"{name}.pdf"), prefer_css_page_size=True, print_background=True)
            print(name + ".pdf", "検算", len(Z.CHK), "件OK（第1回の分もふくむ）")
        br.close()
    if bad: raise SystemExit("はみ出しあり")
