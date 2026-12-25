"""高1 三角比・図形の性質の復習。12/25（金）の授業（12/25 先生の依頼「三角比と図形の性質の復習プリントをPDF4ページで」）。
A4 縦・4ページ：その1 三角比（8問）／その2 正弦定理・余弦定理・面積（8問）／その3 図形の性質 三角形（図つき4問）／その4 図形の性質 円（図つき4問）。
紙面は k1_keiryou_zukei_1 と同じ形で、数と問題の型を変えた。式は SymPy、図は座標で検算。
問題 pdf/k1_keiryou_zukei_2.pdf と、赤で答え・途中式を書きこんだ pdf/k1_keiryou_zukei_2_ans.pdf。
  cd tools && python3 k1_keiryou_zukei_2.py
"""
import io, math
from sympy import sqrt, simplify, sin, cos, tan, pi, Rational
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
import k1_fukushuu_matome_1 as M
import k1_fukushuu_1gakki as G
import k1_zukei_teiki_1 as Z
import k1_en_seishitsu_1 as E
from k1_zukei_teiki_1 import P, add, dist, lerp, tri_sides, tri_angles, incenter, ok
from k1_en_seishitsu_1 import C, ang_ok
from k1_sankaku_shin_1 import names
from k1_ceva_mene_1 import ratio, ceva, ceva_fig, mene, mene_fig
from k1_en_naisetsu_1 import F, incircle_fig

NAME = "k1_keiryou_zukei_2"
D = lambda d: d*pi/180
R_ = Rational
def eq(a, b): return simplify(a - b) == 0

def header(i, Pg):
    t = f'高1 三角比・図形の性質の復習　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if E.ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div>')
M.header = header

TEXT_PAGES = [
 dict(title="その1　三角比",
  point=r"<span class=nw>$\sin^2\theta+\cos^2\theta=1$</span>　<span class=nw>$\tan\theta=\dfrac{\sin\theta}{\cos\theta}$</span>　<span class=nw>$1+\tan^2\theta=\dfrac{1}{\cos^2\theta}$</span><br>"
        r"<b>鈍角</b>（$90^\circ<\theta<180^\circ$）では $\sin\theta>0$，$\cos\theta<0$，$\tan\theta<0$。<br>"
        r"<span class=nw>$\sin(180^\circ-\theta)=\sin\theta$</span>　<span class=nw>$\cos(180^\circ-\theta)=-\cos\theta$</span>　<span class=nw>$\sin(90^\circ-\theta)=\cos\theta$</span>",
  lead="次の問いに答えよ。",
  qs=[
   (r"$\angle\mathrm{C}=90^\circ$，$\mathrm{AC}=15$，$\mathrm{BC}=8$ の直角三角形 ABC で，$\sin A$，$\cos A$，$\tan A$",
    r"\sin A=\dfrac{8}{17},\ \cos A=\dfrac{15}{17},\ \tan A=\dfrac{8}{15}", [r"$\mathrm{AB}=\sqrt{15^2+8^2}=17$"], lambda: 15**2+8**2 == 17**2),
   (r"$\theta$ は鋭角，$\sin\theta=\dfrac{1}{3}$ のとき，$\cos\theta$ と $\tan\theta$", r"\cos\theta=\dfrac{2\sqrt{2}}{3},\ \tan\theta=\dfrac{\sqrt{2}}{4}",
    [r"$\cos^2\theta=1-\dfrac{1}{9}=\dfrac{8}{9}$，$\cos\theta>0$", r"$\tan\theta=\dfrac{1}{3}\div\dfrac{2\sqrt{2}}{3}=\dfrac{1}{2\sqrt{2}}$"],
    lambda: eq((2*sqrt(2)/3)**2+R_(1, 9), 1) and eq(R_(1, 3)/(2*sqrt(2)/3), sqrt(2)/4)),
   (r"$\theta$ は鈍角，$\cos\theta=-\dfrac{3}{4}$ のとき，$\sin\theta$ と $\tan\theta$", r"\sin\theta=\dfrac{\sqrt{7}}{4},\ \tan\theta=-\dfrac{\sqrt{7}}{3}",
    [r"$\sin^2\theta=1-\dfrac{9}{16}=\dfrac{7}{16}$，$\sin\theta>0$", r"$\tan\theta=\dfrac{\sqrt{7}}{4}\div\left(-\dfrac{3}{4}\right)$"],
    lambda: eq((sqrt(7)/4)**2+R_(9, 16), 1) and eq(sqrt(7)/4/R_(-3, 4), -sqrt(7)/3)),
   (r"$\theta$ は鈍角，$\tan\theta=-3$ のとき，$\cos\theta$ と $\sin\theta$", r"\cos\theta=-\dfrac{\sqrt{10}}{10},\ \sin\theta=\dfrac{3\sqrt{10}}{10}",
    [r"$\dfrac{1}{\cos^2\theta}=1+9=10$，$\cos\theta<0$", r"$\sin\theta=\tan\theta\cos\theta=-3\times\left(-\dfrac{1}{\sqrt{10}}\right)$"],
    lambda: eq((3*sqrt(10)/10)/(-sqrt(10)/10), -3) and eq((sqrt(10)/10)**2+(3*sqrt(10)/10)**2, 1)),
   (r"$0^\circ\leqq\theta\leqq180^\circ$ で $\cos\theta=-\dfrac{\sqrt{3}}{2}$ をみたす $\theta$", r"\theta=150^\circ",
    [r"$\cos30^\circ=\dfrac{\sqrt{3}}{2}$ だから $180^\circ-30^\circ$"], lambda: eq(cos(D(150)), -sqrt(3)/2)),
   (r"$0^\circ\leqq\theta\leqq180^\circ$ で $2\sin\theta=\sqrt{2}$ をみたす $\theta$", r"\theta=45^\circ,\ 135^\circ",
    [r"$\sin\theta=\dfrac{\sqrt{2}}{2}$　単位円で $y=\dfrac{\sqrt{2}}{2}$ の点は2つ", r"$45^\circ$ と $180^\circ-45^\circ$"],
    lambda: eq(2*sin(D(45)), sqrt(2)) and eq(2*sin(D(135)), sqrt(2))),
   (r"$\sin\theta-\cos\theta=\dfrac{1}{3}$ のとき，$\sin\theta\cos\theta$ の値", r"\dfrac{4}{9}",
    [r"両辺を2乗：$1-2\sin\theta\cos\theta=\dfrac{1}{9}$", r"$2\sin\theta\cos\theta=\dfrac{8}{9}$"], lambda: 1-2*R_(4, 9) == R_(1, 9)),
   (r"$\sin^2 35^\circ+\sin^2 125^\circ$ の値", r"1",
    [r"$\sin125^\circ=\sin(180^\circ-55^\circ)=\sin55^\circ$", r"$\sin55^\circ=\sin(90^\circ-35^\circ)=\cos35^\circ$", r"$\sin^2 35^\circ+\cos^2 35^\circ=1$"],
    lambda: abs(math.sin(math.radians(35))**2+math.sin(math.radians(125))**2-1) < 1e-12),
  ]),
 dict(title="その2　正弦定理・余弦定理・面積",
  point=r"<b>正弦定理</b> $\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}=2R$　<b>余弦定理</b> <span class=nw>$a^2=b^2+c^2-2bc\cos A$</span><div style='height:1.5mm'></div>"
        r"<b>面積</b> $S=\dfrac{1}{2}bc\sin A$　<b>内接円の半径</b> $S=\dfrac{1}{2}r(a+b+c)$。<b>角と向かいの辺</b>がそろっていたら正弦定理，<b>3辺</b>か<b>2辺とはさむ角</b>なら余弦定理。",
  lead=r"△ABC について答えよ（$a=\mathrm{BC},\ b=\mathrm{CA},\ c=\mathrm{AB}$，$R$ は外接円の半径）。",
  qs=[
   (r"$B=30^\circ$，$b=5$ のとき，$R$", r"R=5", [r"$2R=\dfrac{5}{\sin30^\circ}=5\div\dfrac{1}{2}=10$"], lambda: eq(5/sin(D(30))/2, 5)),
   (r"$A=45^\circ$，$B=60^\circ$，$a=2\sqrt{2}$ のとき，$b$", r"b=2\sqrt{3}",
    [r"$\dfrac{2\sqrt{2}}{\sin45^\circ}=\dfrac{b}{\sin60^\circ}$", r"$b=2\sqrt{2}\times\dfrac{\sqrt{3}}{2}\div\dfrac{\sqrt{2}}{2}$"],
    lambda: eq(2*sqrt(2)*sin(D(60))/sin(D(45)), 2*sqrt(3))),
   (r"$b=\sqrt{2}$，$c=3$，$A=45^\circ$ のとき，$a$", r"a=\sqrt{5}", [r"$a^2=2+9-2\cdot\sqrt{2}\cdot3\cdot\dfrac{\sqrt{2}}{2}=11-6=5$"],
    lambda: eq(2+9-2*sqrt(2)*3*cos(D(45)), 5)),
   (r"$a=13$，$b=7$，$c=8$ のとき，$A$", r"A=120^\circ", [r"$\cos A=\dfrac{49+64-169}{2\cdot7\cdot8}=\dfrac{-56}{112}=-\dfrac{1}{2}$"],
    lambda: R_(49+64-169, 112) == cos(D(120))),
   (r"$a=6$，$c=4\sqrt{2}$，$B=135^\circ$ のとき，面積 $S$", r"S=12", [r"$S=\dfrac{1}{2}\cdot6\cdot4\sqrt{2}\cdot\dfrac{\sqrt{2}}{2}$"],
    lambda: eq(R_(1, 2)*6*4*sqrt(2)*sin(D(135)), 12)),
   (r"$a=7$，$b=8$，$c=9$ のとき，面積 $S$", r"S=12\sqrt{5}",
    [r"$\cos A=\dfrac{64+81-49}{2\cdot8\cdot9}=\dfrac{2}{3}$", r"$\sin A=\sqrt{1-\dfrac{4}{9}}=\dfrac{\sqrt{5}}{3}$", r"$S=\dfrac{1}{2}\cdot8\cdot9\cdot\dfrac{\sqrt{5}}{3}$"],
    lambda: R_(64+81-49, 144) == R_(2, 3) and eq(sqrt(12*5*4*3), 12*sqrt(5)) and eq(36*sqrt(5)/3, 12*sqrt(5))),
   (r"(6) の △ABC の内接円の半径 $r$", r"r=\sqrt{5}", [r"$12\sqrt{5}=\dfrac{1}{2}r(7+8+9)=12r$"], lambda: eq(12*sqrt(5)/12, sqrt(5))),
   (r"$\sin A:\sin B:\sin C=5:7:8$ のとき，$B$", r"B=60^\circ",
    [r"$a:b:c=5:7:8$ だから $a=5k,\ b=7k,\ c=8k$", r"$\cos B=\dfrac{25k^2+64k^2-49k^2}{2\cdot5k\cdot8k}=\dfrac{40}{80}=\dfrac{1}{2}$"],
    lambda: R_(25+64-49, 80) == cos(D(60))),
  ]),
]

# ---------- その3 図形の性質（三角形） ----------
def page3():
    it = []
    A, B, Cc = tri_sides(9, 8, 10); Dd = lerp(B, Cc, 5/9)
    ok("3-1", dist(B, Dd), 5); ang_ok("3-1b", A, B, Dd, E.angle_at(A, Dd, Cc))
    f = F(22); f.poly(A, B, Cc); f.seg(A, Dd, 1.4); f.bis_dots(A, B, Dd, Cc)
    names(f, A, B, Cc); f.name(Dd, "D", (0, -1)); f.lab(A, B, "10"); f.lab(Cc, A, "8"); f.ctr = None; f.arc(B, Cc, "9", -1, .75); f.lab(B, Dd, "x", 1, .3)
    it.append((f.svg(), [r"$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}=10:8=5:4$", r"$x=9\times\dfrac{5}{9}$"], r"x=5", r"AD は ∠A の二等分線"))
    A, B, Cc = tri_angles(58, 52); I = incenter(A, B, Cc)
    ang_ok("3-2a", B, I, Cc, 26); ang_ok("3-2b", Cc, I, B, 35); ang_ok("3-2", A, B, Cc, 58)
    f = F(215); f.poly(A, B, Cc); f.circle(I, I[1], 1.2); f.seg(I, B, 1.2); f.seg(I, Cc, 1.2); f.dot(I, r=2)
    names(f, A, B, Cc); f.text(add(I, (0, 14/f.s)), "I", 14); f.angmark(B, I, Cc, "26°", .6, 1.3); f.angmark(Cc, I, B, None, .45); f.text(add(Cc, (-41/f.s, 10/f.s)), "35°", 13); f.angmark(A, B, Cc, "x")
    it.append((f.svg(), [r"$\angle\mathrm{B}=26^\circ\times2=52^\circ$，$\angle\mathrm{C}=35^\circ\times2=70^\circ$", r"$x=180^\circ-(52^\circ+70^\circ)$"],
               r"x=58^\circ", r"I は △ABC の内心"))
    pts = ceva(3, 4, 2); A, B, Cc, O, Pp, Q, R = pts
    ok("3-3a", ratio(A, R, B), 4/3); ok("3-3b", ratio(B, Pp, Cc), 3/6); ok("3-3", ratio(Cc, Q, A)*4, 6)
    f = ceva_fig(pts); f.lab(A, R, "4"); f.lab(R, B, "3"); f.lab(B, Pp, "3"); f.lab(Pp, Cc, "6"); f.lab(Cc, Q, "x"); f.lab(Q, A, "4")
    it.append((f.svg(), [r"チェバの定理より $\dfrac{4}{3}\cdot\dfrac{3}{6}\cdot\dfrac{x}{4}=1$", r"$\dfrac{x}{6}=1$"], r"x=6",
               r"AP，BQ，CR は1点 O で交わる"))
    pts = mene(3, 4, 9, 4); A, B, Cc, Pp, Q, R = pts
    ok("3-4a", ratio(A, R, B), 3/4); ok("3-4b", ratio(A, Q, Cc), 9/4); ok("3-4", dist(Cc, Pp)/dist(B, Cc)*10, 5)
    f = mene_fig(pts); f.lab(A, R, "3"); f.lab(R, B, "4"); f.lab(A, Q, "9"); f.lab(B, Cc, "10"); f.ctr = None; f.lab(Q, Cc, "4", -1, .3); f.lab(Cc, Pp, "x", -1, .3)
    it.append((f.svg(), [r"メネラウスの定理より $\dfrac{3}{4}\cdot\dfrac{10+x}{x}\cdot\dfrac{4}{9}=1$", r"$10+x=3x$"], r"x=5",
               r"直線 PR は AB，AC，BC の延長と交わる"))
    return dict(title="その3　図形の性質（三角形）",
        point=r"<b>角の二等分線</b>：$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}$。<b>内心</b>：角の二等分線の交点（内接円の中心）。<br>"
              r"<b>チェバ</b>（3本の線が1点で交わる）・<b>メネラウス</b>（1本の直線が横切る）：頂点 → 分点 → 頂点 → … と1周で $=1$",
        lead="次の図で，$x$ を求めよ。", items=it)

# ---------- その4 図形の性質（円） ----------
def page4():
    it = []
    O0 = P(0, 0); A, B, Cc, Dd = C(100), C(200), C(275), C(340)
    ang_ok("4-1a", O0, B, Dd, 140); ang_ok("4-1b", A, B, Dd, 70); ang_ok("4-1", Cc, B, Dd, 110)
    f = F(100); f.circle(O0, 1); f.poly(A, B, Cc, Dd); f.seg(O0, B, 1.2); f.seg(O0, Dd, 1.2); f.dot(O0, r=2); f.text(add(O0, (0, 14/f.s)), "O", 13)
    for p, n in zip((A, B, Cc, Dd), "ABCD"): f.out(p, n)
    f.angmark(O0, B, Dd, "140°", .25); f.angmark(Cc, B, Dd, "x", .3)
    it.append((f.svg(), [r"円周角は中心角の半分だから $\angle\mathrm{A}=140^\circ\div2=70^\circ$", r"向かい合う角の和は $180^\circ$ だから $x=180^\circ-70^\circ$"],
               r"x=110^\circ", r"四角形 ABCD は円 O に内接する"))
    A, B, Cc, Dd = C(110), C(200), C(300), C(0)
    ang_ok("4-2a", A, B, Cc, 50); ang_ok("4-2b", B, Cc, Dd, 30); ang_ok("4-2", Cc, B, Dd, 100)
    f = F(100); f.circle(O0, 1); f.poly(A, B, Cc, Dd); f.seg(A, Cc, 1.2); f.seg(B, Dd, 1.2)
    for p, n in zip((A, B, Cc, Dd), "ABCD"): f.out(p, n)
    f.angmark(A, B, Cc, "50°", .35); f.angmark(B, Cc, Dd, "30°", .5); f.angmark(Cc, B, Dd, None, .3); f.text(add(Cc, (-15/f.s, 21/f.s)), "x", 13, True)
    it.append((f.svg(), [r"弧 CD の円周角より $\angle\mathrm{CAD}=\angle\mathrm{CBD}=30^\circ$", r"$\angle\mathrm{BAD}=50^\circ+30^\circ=80^\circ$", r"$x=180^\circ-80^\circ$"],
               r"x=100^\circ", r"四角形 ABCD は円に内接する。$\angle\mathrm{BCD}$"))
    d = 1/math.sin(math.radians(24)); Pp = P(d, 0); A, B, Cc = C(66), C(-66), C(170)
    ang_ok("4-3a", Pp, A, B, 48); ang_ok("4-3b", O0, A, B, 132); ang_ok("4-3", Cc, A, B, 66)
    f = F(62); f.circle(O0, 1); f.seg(Pp, A); f.seg(Pp, B); f.seg(O0, A, 1.1); f.seg(O0, B, 1.1); f.seg(Cc, A, 1.3); f.seg(Cc, B, 1.3); f.dot(O0, r=2)
    f.right(A, O0, Pp); f.right(B, O0, Pp)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.name(Pp, "P", (1, 0)); f.text(add(O0, (13/f.s, 0)), "O", 13)
    f.angmark(Pp, A, B, "48°", .45); f.angmark(Cc, A, B, "x", .3)
    it.append((f.svg(), [r"接線は半径に垂直なので $\angle\mathrm{OAP}=\angle\mathrm{OBP}=90^\circ$", r"$\angle\mathrm{AOB}=360^\circ-(90^\circ+90^\circ+48^\circ)=132^\circ$", r"$x=132^\circ\div2$"],
               r"x=66^\circ", r"PA，PB は円 O の接線，A，B は接点。$\angle\mathrm{ACB}$"))
    f, A, B, Cc, I, L, Mm, N = incircle_fig(13, 9, 10, 17)
    ok("4-4", dist(A, N), 3)
    f.arc(A, B, "10", 1, .6); f.arc(Cc, A, "9", 1, .6); f.arc(B, Cc, "13", 1, .8)
    it.append((f.svg(), [r"$\mathrm{AN}=\mathrm{AM}=x$ とすると $\mathrm{BL}=\mathrm{BN}=10-x$，$\mathrm{CL}=\mathrm{CM}=9-x$",
                          r"$\mathrm{BC}$ について $(10-x)+(9-x)=13$", r"$19-2x=13$"], r"\mathrm{AN}=3",
               r"円 O は △ABC の内接円，L，M，N は接点。AN の長さ"))
    return dict(title="その4　図形の性質（円）",
        point=r"<b>円周角</b>＝中心角の半分（同じ弧なら等しい）。<b>円に内接する四角形</b>：向かい合う角の和は $180^\circ$<br>"
              r"<b>接線</b>は接点を通る半径に垂直，円の外の点からの<b>接線の長さは等しい</b>（内接円でも使う）。",
        lead="次の図で，$x$ や長さを求めよ。", items=it)

if __name__ == "__main__":
    n = 0
    for Pg in TEXT_PAGES:
        for q, a, _, chk in Pg["qs"]:
            assert chk(), (Pg["title"], q); n += 1
    print("検算（式）", n, "問OK")
    bad = 0
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page()
        for ans, name in [(False, NAME), (True, NAME + "_ans")]:
            E.ANS = ans; Z.CHK.clear()
            p3, p4 = page3(), page4()
            b1, o1 = M.render(pg, G.CSS + '.sol>div{margin:.9mm 0}', "".join(M.text_page(i, Pg) for i, Pg in enumerate(TEXT_PAGES)))
            b2, o2 = M.render(pg, E.CSS + '.sol>div{margin:1.4mm 0}', M.fig_page(2, p3) + M.fig_page(3, p4))
            if o1 or o2: bad += 1; print("!! はみ出し", name, o1, o2)
            w = PdfWriter()
            for b in (b1, b2):
                for p in PdfReader(io.BytesIO(b)).pages: w.add_page(p)
            assert len(w.pages) == 4, len(w.pages)
            with open(Z.OUT / f"{name}.pdf", "wb") as fp: w.write(fp)
            print(name + ".pdf", "検算（図）", len(Z.CHK), "件OK")
        br.close()
    if bad: raise SystemExit("はみ出しあり")
