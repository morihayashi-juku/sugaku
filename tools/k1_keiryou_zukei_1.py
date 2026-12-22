"""高1 図形と計量・図形の性質の練習。12/22（火）の授業（12/22 先生の依頼「図形と計量と図形の性質のところのプリントを4枚で」）。
A4 縦・4ページ：その1 三角比（8問）／その2 正弦定理・余弦定理・面積（8問）／その3 図形の性質 三角形（図つき4問）／その4 図形の性質 円（図つき4問）。
紙面は k1_fukushuu_matome_1 と同じ（1・2ページ＝式の紙面、3・4ページ＝図の紙面。pypdf でつなぐ）。式は SymPy、図は座標で検算。前のプリントと数を変えた。
問題 pdf/k1_keiryou_zukei_1.pdf と、赤で答え・途中式を書きこんだ pdf/k1_keiryou_zukei_1_ans.pdf。
  cd tools && python3 k1_keiryou_zukei_1.py
"""
import io, math
from sympy import sqrt, simplify, sin, cos, tan, pi, Rational, solve, symbols
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
import k1_fukushuu_matome_1 as M
import k1_fukushuu_1gakki as G
import k1_zukei_teiki_1 as Z
import k1_en_seishitsu_1 as E
from k1_zukei_teiki_1 import P, add, sub, mul, lerp, dist, unit, tri_angles, circumcenter, ok
from k1_en_seishitsu_1 import C, ang_ok
from k1_sankaku_shin_1 import names
from k1_ceva_mene_1 import TRI, ratio, ceva, ceva_fig
from k1_en_naisetsu_1 import F, inter, right_fig

NAME = "k1_keiryou_zukei_1"
D = lambda d: d*pi/180
s_, c_ = symbols("s c", real=True)

def header(i, Pg):
    t = f'高1 図形と計量・図形の性質　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if E.ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div>')
M.header = header

TEXT_PAGES = [
 dict(title="その1　三角比",
  point=r"直角三角形で　$\sin A=\dfrac{\text{対辺}}{\text{斜辺}}$，$\cos A=\dfrac{\text{となりの辺}}{\text{斜辺}}$，$\tan A=\dfrac{\text{対辺}}{\text{となりの辺}}$。"
        r"<span class=nw>$\sin^2\theta+\cos^2\theta=1$</span>　<span class=nw>$1+\tan^2\theta=\dfrac{1}{\cos^2\theta}$</span><br>"
        r"$90^\circ<\theta<180^\circ$（鈍角）では $\cos\theta<0$，$\tan\theta<0$。$\sin(180^\circ-\theta)=\sin\theta$，$\cos(180^\circ-\theta)=-\cos\theta$",
  lead="次の問いに答えよ。",
  qs=[
   (r"$\angle\mathrm{C}=90^\circ$，$\mathrm{AB}=13$，$\mathrm{BC}=5$ の直角三角形 ABC で，$\sin A$，$\cos A$，$\tan A$",
    r"\sin A=\dfrac{5}{13},\ \cos A=\dfrac{12}{13},\ \tan A=\dfrac{5}{12}", [r"$\mathrm{AC}=\sqrt{13^2-5^2}=12$"], lambda: 13**2-5**2 == 144),
   (r"$\theta$ は鋭角，$\cos\theta=\dfrac{2}{3}$ のとき，$\sin\theta$ と $\tan\theta$", r"\sin\theta=\dfrac{\sqrt{5}}{3},\ \tan\theta=\dfrac{\sqrt{5}}{2}",
    [r"$\sin^2\theta=1-\dfrac{4}{9}=\dfrac{5}{9}$，$\sin\theta>0$", r"$\tan\theta=\dfrac{\sqrt{5}}{3}\div\dfrac{2}{3}$"],
    lambda: simplify((sqrt(5)/3)**2+Rational(4, 9)-1) == 0),
   (r"$\theta$ は鋭角，$\tan\theta=2$ のとき，$\cos\theta$ と $\sin\theta$", r"\cos\theta=\dfrac{\sqrt{5}}{5},\ \sin\theta=\dfrac{2\sqrt{5}}{5}",
    [r"$\dfrac{1}{\cos^2\theta}=1+4=5$ より $\cos\theta=\dfrac{1}{\sqrt{5}}$", r"$\sin\theta=\tan\theta\cos\theta=\dfrac{2}{\sqrt{5}}$"],
    lambda: simplify((sqrt(5)/5)**2+(2*sqrt(5)/5)**2-1) == 0),
   (r"$\sin135^\circ$，$\cos120^\circ$，$\tan150^\circ$ の値", r"\dfrac{\sqrt{2}}{2},\ -\dfrac{1}{2},\ -\dfrac{\sqrt{3}}{3}",
    [r"$\sin135^\circ=\sin45^\circ$，$\cos120^\circ=-\cos60^\circ$", r"$\tan150^\circ=-\tan30^\circ$"],
    lambda: simplify(sin(D(135))-sqrt(2)/2) == 0 and simplify(cos(D(120))+Rational(1, 2)) == 0 and simplify(tan(D(150))+sqrt(3)/3) == 0),
   (r"$0^\circ\leqq\theta\leqq180^\circ$ で $\sin\theta=\dfrac{\sqrt{3}}{2}$ をみたす $\theta$", r"\theta=60^\circ,\ 120^\circ",
    [r"単位円で $y=\dfrac{\sqrt{3}}{2}$ の点は2つ", r"$60^\circ$ と $180^\circ-60^\circ$"],
    lambda: simplify(sin(D(60))-sqrt(3)/2) == 0 and simplify(sin(D(120))-sqrt(3)/2) == 0),
   (r"$0^\circ\leqq\theta\leqq180^\circ$ で $\tan\theta=-1$ をみたす $\theta$", r"\theta=135^\circ", [r"$\tan45^\circ=1$ だから $180^\circ-45^\circ$"],
    lambda: simplify(tan(D(135))+1) == 0),
   (r"$\theta$ は鈍角，$\sin\theta=\dfrac{4}{5}$ のとき，$\cos\theta$ と $\tan\theta$", r"\cos\theta=-\dfrac{3}{5},\ \tan\theta=-\dfrac{4}{3}",
    [r"$\cos^2\theta=1-\dfrac{16}{25}=\dfrac{9}{25}$，鈍角なので $\cos\theta<0$"], lambda: Rational(16, 25)+Rational(9, 25) == 1),
   (r"$\sin\theta+\cos\theta=\dfrac{1}{2}$ のとき，$\sin\theta\cos\theta$ の値", r"-\dfrac{3}{8}",
    [r"両辺を2乗：$1+2\sin\theta\cos\theta=\dfrac{1}{4}$", r"$2\sin\theta\cos\theta=-\dfrac{3}{4}$"],
    lambda: solve(1+2*s_-Rational(1, 4), s_) == [Rational(-3, 8)]),
  ]),
 dict(title="その2　正弦定理・余弦定理・面積",
  point=r"<b>正弦定理</b> $\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}=2R$　<b>余弦定理</b> <span class=nw>$a^2=b^2+c^2-2bc\cos A$</span><br>"
        r"<b>面積</b> $S=\dfrac{1}{2}bc\sin A$　<b>内接円の半径</b> $S=\dfrac{1}{2}r(a+b+c)$。<b>角と向かいの辺</b>がそろっていたら正弦定理，<b>3辺</b>か<b>2辺とはさむ角</b>なら余弦定理。",
  lead=r"△ABC について答えよ（$a=\mathrm{BC},\ b=\mathrm{CA},\ c=\mathrm{AB}$，$R$ は外接円の半径）。",
  qs=[
   (r"$A=60^\circ$，$a=6$ のとき，$R$", r"R=2\sqrt{3}", [r"$2R=\dfrac{6}{\sin60^\circ}=6\div\dfrac{\sqrt{3}}{2}=\dfrac{12}{\sqrt{3}}=4\sqrt{3}$"],
    lambda: simplify(6/sin(D(60))/2-2*sqrt(3)) == 0),
   (r"$B=45^\circ$，$C=60^\circ$，$b=4$ のとき，$c$", r"c=2\sqrt{6}", [r"$\dfrac{4}{\sin45^\circ}=\dfrac{c}{\sin60^\circ}$", r"$c=4\times\dfrac{\sqrt{3}}{2}\div\dfrac{\sqrt{2}}{2}=\dfrac{4\sqrt{3}}{\sqrt{2}}$"],
    lambda: simplify(4*sin(D(60))/sin(D(45))-2*sqrt(6)) == 0),
   (r"$a=5$，$b=3$，$C=120^\circ$ のとき，$c$", r"c=7", [r"$c^2=25+9-2\cdot5\cdot3\cdot\left(-\dfrac{1}{2}\right)=49$"],
    lambda: simplify(25+9-2*5*3*cos(D(120))-49) == 0),
   (r"$a=\sqrt{7}$，$b=2$，$c=3$ のとき，$A$", r"A=60^\circ", [r"$\cos A=\dfrac{4+9-7}{2\cdot2\cdot3}=\dfrac{6}{12}=\dfrac{1}{2}$"],
    lambda: Rational(4+9-7, 12) == Rational(1, 2)),
   (r"$b=5$，$c=8$，$A=60^\circ$ のとき，面積 $S$", r"S=10\sqrt{3}", [r"$S=\dfrac{1}{2}\cdot5\cdot8\cdot\dfrac{\sqrt{3}}{2}$"],
    lambda: simplify(Rational(1, 2)*5*8*sin(D(60))-10*sqrt(3)) == 0),
   (r"$a=5$，$b=6$，$c=7$ のとき，面積 $S$", r"S=6\sqrt{6}",
    [r"$\cos C=\dfrac{25+36-49}{2\cdot5\cdot6}=\dfrac{1}{5}$", r"$\sin C=\sqrt{1-\dfrac{1}{25}}=\dfrac{2\sqrt{6}}{5}$", r"$S=\dfrac{1}{2}\cdot5\cdot6\cdot\dfrac{2\sqrt{6}}{5}$"],
    lambda: simplify(Rational(1, 2)*5*6*sqrt(1-Rational(1, 25))-6*sqrt(6)) == 0),
   (r"(6) の △ABC の内接円の半径 $r$", r"r=\dfrac{2\sqrt{6}}{3}", [r"$6\sqrt{6}=\dfrac{1}{2}r(5+6+7)=9r$"],
    lambda: simplify(6*sqrt(6)/9-2*sqrt(6)/3) == 0),
   (r"$a=2\sqrt{3}$，$b=2$，$A=60^\circ$ のとき，$B$", r"B=30^\circ",
    [r"$\dfrac{2\sqrt{3}}{\sin60^\circ}=\dfrac{2}{\sin B}$ より $\sin B=\dfrac{1}{2}$", r"$b<a$ だから $B<A$，$B=150^\circ$ は合わない"],
    lambda: simplify(2*sin(D(60))/(2*sqrt(3))-Rational(1, 2)) == 0),
  ]),
]

# ---------- その3 図形の性質（三角形） ----------
def page3():
    it = []
    A, B, Cc = P(2.4, 4.6), P(0, 0), P(6.8, 0); Dd, Ee = lerp(A, B, 6/9), lerp(A, Cc, 6/9)
    ok("3-1", dist(A, Ee)/dist(Ee, Cc)*2, 4)
    f = F(30); f.poly(A, B, Cc); f.seg(Dd, Ee, 1.6); f.par(Dd, Ee); f.par(B, Cc)
    names(f, A, B, Cc); f.name(Dd, "D", (-1, .3)); f.name(Ee, "E", (1, .3)); f.lab(A, Dd, "6"); f.lab(Dd, B, "3"); f.lab(A, Ee, "x"); f.lab(Ee, Cc, "2")
    it.append((f.svg(), [r"$\mathrm{AD}:\mathrm{DB}=\mathrm{AE}:\mathrm{EC}$", r"$6:3=x:2$", r"$3x=12$"], r"x=4", r"DE∥BC"))
    A, B, Cc = tri_angles(65, 55); O = circumcenter(A, B, Cc)
    ang_ok("3-2a", B, O, Cc, 25); ang_ok("3-2", A, B, Cc, 65)
    f = F(200); f.poly(A, B, Cc); f.circle(O, dist(O, A), 1.2); f.seg(O, B, 1.2); f.seg(O, Cc, 1.2); f.dot(O, r=2)
    names(f, A, B, Cc); f.text(add(O, (0, 16/f.s)), "O", 14); f.angmark(B, O, Cc, "25°", .5); f.angmark(A, B, Cc, "x")
    it.append((f.svg(), [r"$\mathrm{OB}=\mathrm{OC}$ だから $\angle\mathrm{OCB}=25^\circ$", r"$\angle\mathrm{BOC}=180^\circ-50^\circ=130^\circ$",
                          r"$x=\angle\mathrm{BOC}\div2$"], r"x=65^\circ", r"O は △ABC の外心"))
    pts = ceva(5, 2, 3); A, B, Cc, O, Pp, Q, R = pts
    ok("3-3a", ratio(A, R, B), 2/5); ok("3-3b", ratio(B, Pp, Cc), 3/2); ok("3-3", ratio(Cc, Q, A)*3, 5)
    f = ceva_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "5"); f.lab(B, Pp, "3"); f.lab(Pp, Cc, "2"); f.lab(Cc, Q, "x"); f.lab(Q, A, "3")
    it.append((f.svg(), [r"チェバの定理より $\dfrac{2}{5}\cdot\dfrac{3}{2}\cdot\dfrac{x}{3}=1$", r"$\dfrac{x}{5}=1$"], r"x=5",
               r"AP，BQ，CR は1点 O で交わる"))
    A, B, Cc = TRI; R = lerp(A, B, 1/3); Pp = lerp(B, Cc, 2/3); O = inter(A, Pp, Cc, R)
    ok("3-4", ratio(A, O, Pp), 3/2)
    f = F(33); f.poly(A, B, Cc); f.seg(A, Pp, 1.2); f.seg(Cc, R, 1.2); f.dot(O, r=2); f.dot(Pp, r=2); f.dot(R, r=2)
    names(f, A, B, Cc); f.name(Pp, "P", (0, -1)); f.name(R, "R", (-1, .5)); f.text(add(O, (-13/f.s, 6/f.s)), "O", 13)
    it.append((f.svg(), [r"△ABP と直線 RC でメネラウスの定理", r"$\dfrac{\mathrm{AR}}{\mathrm{RB}}\cdot\dfrac{\mathrm{BC}}{\mathrm{CP}}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$",
                          r"$\dfrac{1}{2}\cdot\dfrac{3}{1}\cdot\dfrac{\mathrm{PO}}{\mathrm{OA}}=1$ より $\dfrac{\mathrm{PO}}{\mathrm{OA}}=\dfrac{2}{3}$"],
               r"\mathrm{AO}:\mathrm{OP}=3:2", r"$\mathrm{AR}:\mathrm{RB}=1:2$，$\mathrm{BP}:\mathrm{PC}=2:1$。AP と CR の交点 O について，$\mathrm{AO}:\mathrm{OP}$"))
    return dict(title="その3　図形の性質（三角形）",
        point=r"<b>平行線と比</b>：$\mathrm{AD}:\mathrm{DB}=\mathrm{AE}:\mathrm{EC}$。<b>外心</b>：$\mathrm{OA}=\mathrm{OB}=\mathrm{OC}$，$\angle\mathrm{BOC}=2\angle\mathrm{A}$。<br>"
              r"<b>チェバ</b>（3本の線が1点で交わる）・<b>メネラウス</b>（1本の直線が横切る）：どちらも頂点 → 分点 → 頂点 → … と1周して $=1$。",
        lead="次の図で，$x$ や比を求めよ。", items=it)

# ---------- その4 図形の性質（円） ----------
def page4():
    it = []
    O0 = P(0, 0); A, B, Cc = C(180), C(0), C(110)
    ang_ok("4-1a", B, A, Cc, 35); ang_ok("4-1", A, B, Cc, 55)
    f = F(100); f.circle(O0, 1); f.poly(A, B, Cc); f.dot(O0, r=2); f.text(add(O0, (0, -14/f.s)), "O", 13)
    f.out(A, "A"); f.out(B, "B"); f.out(Cc, "C"); f.angmark(B, A, Cc, "35°", .35); f.angmark(A, B, Cc, "x", .35); f.right(Cc, A, B)
    it.append((f.svg(), [r"直径に対する円周角は $90^\circ$ だから $\angle\mathrm{ACB}=90^\circ$", r"$x=180^\circ-(90^\circ+35^\circ)$"], r"x=55^\circ",
               r"AB は円 O の直径"))
    A, B, Cc, Dd = C(130), C(200), C(300), C(50); Ee = add(Cc, mul(unit(sub(Cc, B)), .7))
    ang_ok("4-2a", Cc, Dd, Ee, 105); ang_ok("4-2b", B, A, Dd, 40); ang_ok("4-2", Dd, A, B, 35)
    f = F(100); f.circle(O0, 1); f.poly(A, B, Cc, Dd); f.seg(B, Dd, 1.2); f.seg(Cc, Ee)
    for p, n in zip((A, B, Cc, Dd), "ABCD"): f.out(p, n)
    f.name(Ee, "E", (1, -.2)); f.angmark(Cc, Dd, Ee, "105°", .3); f.angmark(B, A, Dd, "40°", .45); f.angmark(Dd, A, B, "x", .45)
    it.append((f.svg(), [r"外角は向かいの内角に等しいから $\angle\mathrm{A}=105^\circ$", r"△ABD で $x=180^\circ-(105^\circ+40^\circ)$"], r"x=35^\circ",
               r"四角形 ABCD は円に内接，E は BC の延長上。$\angle\mathrm{ADB}$"))
    d = 1/math.sin(math.radians(28)); Pp = P(d, 0); A, B = C(62), C(-62)
    ang_ok("4-3a", Pp, A, B, 56); ang_ok("4-3", O0, A, B, 124)
    f = F(62); f.circle(O0, 1); f.seg(Pp, A); f.seg(Pp, B); f.seg(O0, A, 1.1); f.seg(O0, B, 1.1); f.dot(O0, r=2)
    f.right(A, O0, Pp); f.right(B, O0, Pp)
    f.out(A, "A"); f.out(B, "B"); f.name(Pp, "P", (1, 0)); f.text(add(O0, (-14/f.s, 4/f.s)), "O", 13)
    f.angmark(Pp, A, B, "56°", .45); f.angmark(O0, A, B, "x", .25)
    it.append((f.svg(), [r"接線は半径に垂直なので $\angle\mathrm{OAP}=\angle\mathrm{OBP}=90^\circ$", r"四角形 OAPB の内角の和 $360^\circ$ より", r"$x=360^\circ-(90^\circ+90^\circ+56^\circ)$"],
               r"x=124^\circ", r"PA，PB は円 O の接線，A，B は接点。$\angle\mathrm{AOB}$"))
    f, A, B, Cc, I, r, Pp, Q, R = right_fig(8, 6, 10, 19, "C")
    ok("4-4", r, 2)
    f.arc(B, Cc, "8", 1, .5); f.arc(Cc, A, "6", 1, .35); f.arc(A, B, "10", 1, .75)
    it.append((f.svg(), [r"四角形 OPCQ は正方形なので $\mathrm{CP}=\mathrm{CQ}=r$", r"$\mathrm{BR}=\mathrm{BP}=8-r$，$\mathrm{AR}=\mathrm{AQ}=6-r$",
                          r"$\mathrm{AB}$ について $(8-r)+(6-r)=10$"], r"r=2", r"$\angle\mathrm{C}=90^\circ$。内接円 O の半径 $r$"))
    return dict(title="その4　図形の性質（円）",
        point=r"<b>直径</b>に対する円周角は $90^\circ$。<b>円に内接する四角形</b>：向かい合う角の和 $180^\circ$，外角＝向かいの内角。<br>"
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
            b1, o1 = M.render(pg, G.CSS, "".join(M.text_page(i, Pg) for i, Pg in enumerate(TEXT_PAGES)))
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
