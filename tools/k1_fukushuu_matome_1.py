"""高1 ここまでの復習（1学期＋2学期）。12/18（金）の授業（12/18 先生の依頼「高1のここまでの復習を4ページで」→「一学期の分もという意味」）。
A4 縦・4ページ：その1 数と式（8問）／その2 2次関数（8問）／その3 図形と計量（8問）／その4 図形の性質（図つき4問）。各ページの上にポイント。
1〜3ページは k1_fukushuu_1gakki と同じ紙面（答えは SymPy で検算）、4ページは k1_fukushuu_zukei_1 と同じ紙面（図は座標から描いて検算）。
問題 pdf/k1_fukushuu_matome_1.pdf と、赤で答え・途中式を書きこんだ pdf/k1_fukushuu_matome_1_ans.pdf。
  cd tools && python3 k1_fukushuu_matome_1.py
"""
import re, io
from sympy import symbols, expand, sqrt, simplify, solve, solveset, S, Interval, Union, Rational, nsimplify, sin, cos, tan, pi, acos
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
import k1_fukushuu_1gakki as G
import k1_zukei_teiki_1 as Z
import k1_en_seishitsu_1 as E
from k1_zukei_teiki_1 import P, add, lerp, dist, tri_sides, tri_angles, incenter, ok
from k1_en_seishitsu_1 import C, ang_ok
from k1_sankaku_shin_1 import names
from k1_ceva_mene_1 import ratio, mene, mene_fig, lab_up
from k1_en_naisetsu_1 import F
from texlib import tex, doc as texdoc

NAME = "k1_fukushuu_matome_1"
x, y, k = symbols("x y k", real=True)
D = lambda d: d*pi/180

TEXT_PAGES = [
 dict(title="その1　数と式（1学期）",
  point=r"展開の公式　<span class=nw>$(x+a)(x+b)=x^2+(a+b)x+ab$</span>　<span class=nw>$(a+b)^2=a^2+2ab+b^2$</span><br>"
        r"因数分解は「たして□・かけて□」，$x^2$ の前に数があるときは<b>たすきがけ</b>。分母の有理化：$\sqrt{a}-\sqrt{b}$ には $\sqrt{a}+\sqrt{b}$ をかける。<br>"
        r"不等式は，<b>負の数でかける・わるときは不等号の向きが逆</b>。",
  lead="(1)・(2) は展開，(3)・(4) は因数分解，(5)・(6) は計算（(6) は分母を有理化），(7)・(8) は不等式を解け。",
  qs=[
   (r"$(x-4)(x+7)$", r"x^2+3x-28", [r"$=x^2+(-4+7)x+(-4)\times7$"], lambda: expand((x-4)*(x+7)) == x**2+3*x-28),
   (r"$(3x+2y)^2$", r"9x^2+12xy+4y^2", [r"$=(3x)^2+2\cdot3x\cdot2y+(2y)^2$"], lambda: expand((3*x+2*y)**2) == 9*x**2+12*x*y+4*y**2),
   (r"$x^2-x-20$", r"(x-5)(x+4)", [r"たして $-1$，かけて $-20$ → $-5$ と $4$"], lambda: expand((x-5)*(x+4)) == x**2-x-20),
   (r"$3x^2-7x+2$", r"(3x-1)(x-2)", [r"たすきがけ：$3x\times(-2)+(-1)\times x=-7x$"], lambda: expand((3*x-1)*(x-2)) == 3*x**2-7*x+2),
   (r"$\sqrt{48}-\sqrt{12}+\sqrt{27}$", r"5\sqrt{3}", [r"$=4\sqrt{3}-2\sqrt{3}+3\sqrt{3}$"], lambda: simplify(sqrt(48)-sqrt(12)+sqrt(27)-5*sqrt(3)) == 0),
   (r"$\dfrac{2}{\sqrt{5}-\sqrt{3}}$", r"\sqrt{5}+\sqrt{3}", [r"$=\dfrac{2(\sqrt{5}+\sqrt{3})}{(\sqrt{5}-\sqrt{3})(\sqrt{5}+\sqrt{3})}=\dfrac{2(\sqrt{5}+\sqrt{3})}{5-3}$"],
    lambda: simplify(2/(sqrt(5)-sqrt(3))-(sqrt(5)+sqrt(3))) == 0),
   (r"$5x-3>2x+9$", r"x>4", [r"$3x>12$"], lambda: solveset(5*x-3 > 2*x+9, x, S.Reals) == Interval.open(4, S.Infinity)),
   (r"$\begin{cases}2x+1\geqq x-2\\3x-4<5\end{cases}$", r"-3\leqq x<3", [r"$x\geqq-3$ と $x<3$ の共通部分"],
    lambda: solveset(2*x+1 >= x-2, x, S.Reals).intersect(solveset(3*x-4 < 5, x, S.Reals)) == Interval.Ropen(-3, 3)),
  ]),
 dict(title="その2　2次関数（1学期）",
  point=r"平方完成して $y=a(x-p)^2+q$ → 頂点 $(p,\ q)$。範囲があるときはグラフをかいて，頂点と両はしを見る。<br>"
        r"2次不等式は，方程式の解 $\alpha<\beta$ を出して　$>0$ なら<b>外側</b>，$<0$ なら<b>間</b>。"
        r"<span class=nw>$x$ 軸と2点で交わる ⇔ $D=b^2-4ac>0$</span>",
  lead="次の問いに答えよ。",
  qs=[
   (r"$y=x^2+6x+5$ の頂点", r"(-3,\ -4)", [r"$=(x+3)^2-9+5=(x+3)^2-4$"], lambda: expand((x+3)**2-4) == x**2+6*x+5),
   (r"$y=-2x^2+8x-3$ の最大値", r"x=2\ \text{で最大値}\ 5", [r"$=-2(x^2-4x)-3=-2(x-2)^2+8-3$"], lambda: expand(-2*(x-2)**2+5) == -2*x**2+8*x-3),
   (r"$y=x^2-2x+3\ \ (0\leqq x\leqq 3)$ の最大値・最小値", r"\begin{gathered}x=3\ \text{で最大値}\ 6\\x=1\ \text{で最小値}\ 2\end{gathered}",
    [r"$=(x-1)^2+2$。頂点 $x=1$ は範囲の中", r"$x=0$ で $3$，$x=3$ で $6$"], lambda: (3**2-2*3+3 == 6) and expand((x-1)**2+2) == x**2-2*x+3),
   (r"頂点が $(1,\ 2)$ で，点 $(3,\ 10)$ を通る放物線", r"y=2(x-1)^2+2", [r"$y=a(x-1)^2+2$ に $(3,\ 10)$ を代入", r"$10=4a+2$ より $a=2$"],
    lambda: (2*(3-1)**2+2) == 10),
   (r"$x^2+4x-1=0$", r"x=-2\pm\sqrt{5}", [r"$x=\dfrac{-4\pm\sqrt{16+4}}{2}=\dfrac{-4\pm2\sqrt{5}}{2}$"], lambda: set(solve(x**2+4*x-1, x)) == {-2+sqrt(5), -2-sqrt(5)}),
   (r"$2x^2-5x-3<0$", r"-\dfrac{1}{2}<x<3", [r"$(2x+1)(x-3)<0$　解の間"], lambda: solveset(2*x**2-5*x-3 < 0, x, S.Reals) == Interval.open(Rational(-1, 2), 3)),
   (r"$x^2-6x+9>0$", r"3\ \text{以外のすべての実数}", [r"$(x-3)^2>0$", r"$x=3$ のときだけ $0$"],
    lambda: solveset(x**2-6*x+9 > 0, x, S.Reals) == Union(Interval.open(-S.Infinity, 3), Interval.open(3, S.Infinity))),
   (r"$y=x^2-4x+k$ のグラフが $x$ 軸と異なる2点で交わる $k$ の値の範囲", r"k<4", [r"$D=(-4)^2-4k>0$", r"$16-4k>0$"],
    lambda: solveset(16-4*k > 0, k, S.Reals) == Interval.open(-S.Infinity, 4)),
  ]),
 dict(title="その3　図形と計量（2学期）",
  point=r"$\sin^2\theta+\cos^2\theta=1$，$\tan\theta=\dfrac{\sin\theta}{\cos\theta}$。"
        r"<b>正弦定理</b> $\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=2R$　<b>余弦定理</b> $a^2=b^2+c^2-2bc\cos A$<br>"
        r"<b>面積</b> $S=\dfrac{1}{2}bc\sin A$。$180^\circ-\theta$ の三角比：$\sin$ はそのまま，$\cos$ は符号が逆。",
  lead=r"(4)〜(8) は △ABC について答えよ（$a=\mathrm{BC},\ b=\mathrm{CA},\ c=\mathrm{AB}$）。",
  qs=[
   (r"$\theta$ は鋭角，$\sin\theta=\dfrac{3}{5}$ のとき，$\cos\theta$ と $\tan\theta$", r"\cos\theta=\dfrac{4}{5},\ \tan\theta=\dfrac{3}{4}",
    [r"$\cos^2\theta=1-\dfrac{9}{25}=\dfrac{16}{25}$，$\cos\theta>0$", r"$\tan\theta=\dfrac{3}{5}\div\dfrac{4}{5}$"],
    lambda: simplify(1-Rational(9, 25)-Rational(16, 25)) == 0),
   (r"$\sin120^\circ$ と $\cos150^\circ$ の値", r"\dfrac{\sqrt{3}}{2},\ -\dfrac{\sqrt{3}}{2}", [r"$\sin120^\circ=\sin60^\circ$，$\cos150^\circ=-\cos30^\circ$"],
    lambda: simplify(sin(D(120))-sqrt(3)/2) == 0 and simplify(cos(D(150))+sqrt(3)/2) == 0),
   (r"$0^\circ\leqq\theta\leqq180^\circ$ で $\cos\theta=-\dfrac{1}{2}$ をみたす $\theta$", r"\theta=120^\circ", [r"$\cos60^\circ=\dfrac{1}{2}$ だから $180^\circ-60^\circ$"],
    lambda: simplify(cos(D(120))+Rational(1, 2)) == 0),
   (r"$A=45^\circ$，$a=6$ のとき，外接円の半径 $R$", r"R=3\sqrt{2}", [r"$2R=\dfrac{6}{\sin45^\circ}=6\div\dfrac{\sqrt{2}}{2}=6\sqrt{2}$"],
    lambda: simplify(6/sin(D(45))/2-3*sqrt(2)) == 0),
   (r"$A=30^\circ$，$B=45^\circ$，$a=4$ のとき，$b$", r"b=4\sqrt{2}", [r"$\dfrac{4}{\sin30^\circ}=\dfrac{b}{\sin45^\circ}$", r"$b=8\times\dfrac{\sqrt{2}}{2}$"],
    lambda: simplify(4*sin(D(45))/sin(D(30))-4*sqrt(2)) == 0),
   (r"$b=3$，$c=5$，$A=60^\circ$ のとき，$a$", r"a=\sqrt{19}", [r"$a^2=9+25-2\cdot3\cdot5\cdot\dfrac{1}{2}=19$"],
    lambda: simplify(9+25-2*3*5*cos(D(60))-19) == 0),
   (r"$a=7$，$b=3$，$c=5$ のとき，$A$", r"A=120^\circ", [r"$\cos A=\dfrac{3^2+5^2-7^2}{2\cdot3\cdot5}=\dfrac{-15}{30}=-\dfrac{1}{2}$"],
    lambda: Rational(9+25-49, 30) == Rational(-1, 2)),
   (r"$b=4$，$c=6$，$A=150^\circ$ のとき，面積 $S$", r"S=6", [r"$S=\dfrac{1}{2}\cdot4\cdot6\cdot\sin150^\circ=12\times\dfrac{1}{2}$"],
    lambda: simplify(Rational(1, 2)*4*6*sin(D(150))-6) == 0),
  ]),
]

def text_page(i, Pg):
    cells = ""
    for n, (q, a, steps, _) in enumerate(Pg["qs"]):
        sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if E.ANS else ''
        cells += (f'<div class="cell"><div class="q"><span class="no">({n+1})</span>{q}</div>{sol}'
                  f'<div class="ans">答　<span class="v">{"$"+a+"$" if E.ANS else ""}</span></div></div>')
    return header(i, Pg) + f'<div class="lead">{Pg["lead"]}</div><div class="grid">{cells}</div><div class="foot">-{i+1}-</div></div>'

def header(i, Pg):
    t = f'高1 ここまでの復習　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if E.ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div>')

# ---------- その4 図形の性質（図つき） ----------
def page4():
    it = []
    A, B, Cc = tri_sides(7, 6, 8); Dd = lerp(B, Cc, 4/7)
    ok("4-1", dist(B, Dd), 4)
    f = F(24); f.poly(A, B, Cc); f.seg(A, Dd, 1.4); f.bis_dots(A, B, Dd, Cc)
    names(f, A, B, Cc); f.name(Dd, "D", (0, -1)); f.lab(A, B, "8"); f.lab(Cc, A, "6"); f.ctr = None; f.arc(B, Cc, "7", -1, .6); f.lab(B, Dd, "x", 1, .3)
    it.append((f.svg(), [r"$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}=8:6=4:3$", r"$x=7\times\dfrac{4}{7}$"], r"x=4", r"AD は ∠A の二等分線"))
    A, B, Cc = tri_angles(64, 56); I = incenter(A, B, Cc)
    ang_ok("4-2", I, B, Cc, 122)
    f = F(200); f.poly(A, B, Cc); f.circle(I, I[1], 1.2); f.seg(I, B, 1.2); f.seg(I, Cc, 1.2); f.dot(I, r=2)
    names(f, A, B, Cc); f.text(add(I, (0, 14/f.s)), "I", 14); f.angmark(A, B, Cc, "64°"); f.angmark(I, B, Cc, "x", .22)
    it.append((f.svg(), [r"$\angle\mathrm{B}+\angle\mathrm{C}=180^\circ-64^\circ=116^\circ$", r"$\angle\mathrm{IBC}+\angle\mathrm{ICB}=116^\circ\div2=58^\circ$",
                          r"$x=180^\circ-58^\circ$"], r"x=122^\circ", r"I は △ABC の内心"))
    pts = mene(2, 3, 2, 1); A, B, Cc, Pp, Q, R = pts
    ok("4-3", dist(Cc, Pp)/dist(B, Cc)*6, 3)
    f = mene_fig(pts); f.lab(A, R, "2"); f.lab(R, B, "3"); f.lab(A, Q, "4"); f.lab(Q, Cc, "2"); f.lab(B, Cc, "6"); lab_up(f, Cc, Pp, "x")
    it.append((f.svg(), [r"メネラウスの定理より", r"$\dfrac{2}{3}\cdot\dfrac{6+x}{x}\cdot\dfrac{2}{4}=1$", r"$6+x=3x$"], r"x=3",
               r"直線 PR は AB，AC，BC の延長と交わる"))
    A, B, Cc, Dd = C(150), C(230), C(290), C(50)
    ang_ok("4-4a", B, A, Cc, 110); ang_ok("4-4b", A, B, Cc, 30); ang_ok("4-4", Dd, A, B, 40)
    f = F(100); f.circle(P(0, 0), 1); f.poly(A, B, Cc, Dd); f.seg(A, Cc, 1.2); f.seg(B, Dd, 1.2)
    for p, n in zip((A, B, Cc, Dd), "ABCD"): f.out(p, n)
    f.angmark(B, A, Cc, "110°", .25); f.angmark(A, B, Cc, "30°", .45); f.angmark(Dd, A, B, "x", .45)
    it.append((f.svg(), [r"円に内接する四角形だから $\angle\mathrm{ADC}=180^\circ-110^\circ=70^\circ$",
                          r"弧 BC の円周角だから $\angle\mathrm{BDC}=\angle\mathrm{BAC}=30^\circ$", r"$x=70^\circ-30^\circ$"], r"x=40^\circ",
               r"四角形 ABCD は円に内接する。$\angle\mathrm{ADB}$"))
    return dict(title="その4　図形の性質（2学期）",
        point=r"<b>角の二等分線</b>：$\mathrm{BD}:\mathrm{DC}=\mathrm{AB}:\mathrm{AC}$。<b>内心</b>：$\angle\mathrm{BIC}=90^\circ+\dfrac{1}{2}\angle\mathrm{A}$。"
              r"<b>メネラウス</b>：頂点 → 分点 → 頂点 → … と1周。<br><b>円</b>：同じ弧の円周角は等しい。円に内接する四角形の向かい合う角の和は $180^\circ$。",
        lead="次の図で，$x$ を求めよ。", items=it)

def fig_page(i, Pg):
    cells = ""
    for n, item in enumerate(Pg["items"]):
        fig, steps, a = item[:3]; extra = item[3] if len(item) > 3 else ""
        sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if E.ANS else ''
        cells += (f'<div class="cell"><div class="q"><span class="no">({n+1})</span>{extra}</div><div class="fig">{fig}</div>{sol}'
                  f'<div class="ans">答　<span class="v">{"$"+a+"$" if E.ANS else ""}</span></div></div>')
    return header(i, Pg) + f'<div class="lead">{Pg["lead"]}</div><div class="grid">{cells}</div><div class="foot">-{i+1}-</div></div>'

def render(pg, css, html):
    pg.set_content(texdoc(css, re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), html))); pg.wait_for_timeout(400); pg.evaluate("document.fonts.ready")
    over = pg.evaluate("""()=>[...document.querySelectorAll('.cell,.page')].filter(e=>e.scrollHeight>e.clientHeight+1).map(e=>e.textContent.slice(0,25))""")
    return pg.pdf(prefer_css_page_size=True, print_background=True), over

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
            p4 = page4()
            b1, o1 = render(pg, G.CSS, "".join(text_page(i, Pg) for i, Pg in enumerate(TEXT_PAGES)))
            b2, o2 = render(pg, E.CSS + '.sol>div{margin:1.4mm 0}', fig_page(3, p4))
            if o1 or o2: bad += 1; print("!! はみ出し", name, o1, o2)
            w = PdfWriter()
            for b in (b1, b2):
                for p in PdfReader(io.BytesIO(b)).pages: w.add_page(p)
            assert len(w.pages) == 4, len(w.pages)
            with open(Z.OUT / f"{name}.pdf", "wb") as fp: w.write(fp)
            print(name + ".pdf", "検算（図）", len(Z.CHK), "件OK")
        br.close()
    if bad: raise SystemExit("はみ出しあり")
