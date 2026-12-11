"""高1 数学A 図形の性質「円に内接する四角形」と「三角形の内接円と接線の長さ」。12/15（火）の授業（12/11 先生の依頼・教科書傍用問題集 139〜144 の写真）。
A4 縦・4ページ（その1〜その4・各4問）。各ページの上にポイント。図は座標から描き、答えは図の座標で確かめる。
問題 pdf/k1_en_naisetsu_1.pdf と、赤で答え・途中式を書きこんだ pdf/k1_en_naisetsu_1_ans.pdf。
  cd tools && python3 k1_en_naisetsu_1.py
その1 円に内接する四角形（角 θ）／その2 四角形が円に内接する条件／その3 内接円と接線の長さ／その4 直角三角形の内接円
"""
import math, re
from playwright.sync_api import sync_playwright
import k1_zukei_teiki_1 as Z
import k1_en_seishitsu_1 as E
from k1_zukei_teiki_1 import P, add, sub, mul, lerp, dist, unit, angle_at, tri_sides, incenter, ok
from k1_en_seishitsu_1 import C, ang_ok
from texlib import tex, doc as texdoc

NAME = "k1_en_naisetsu_1"
O0 = P(0, 0)

class F(E.F):
    def val(self, s): return (s, s in ("x", "y", "θ", "r"))

def ABCD(f, pts, c=O0):
    for p, n in zip(pts, "ABCD"): f.out(p, n, c)

def inter(p1, p2, p3, p4):
    d = (p1[0]-p2[0])*(p3[1]-p4[1]) - (p1[1]-p2[1])*(p3[0]-p4[0])
    t = ((p1[0]-p3[0])*(p3[1]-p4[1]) - (p1[1]-p3[1])*(p3[0]-p4[0])) / d
    return lerp(p1, p2, t)

def foot(p, a, b):
    u = unit(sub(b, a)); t = (p[0]-a[0])*u[0] + (p[1]-a[1])*u[1]
    return add(a, mul(u, t))

def rot(v, deg):
    t = math.radians(deg); return P(v[0]*math.cos(t) - v[1]*math.sin(t), v[0]*math.sin(t) + v[1]*math.cos(t))

# ---------- その1 円に内接する四角形 ----------
def page1():
    it = []
    A, B, Cc, D = C(130), C(220), C(300), C(26)
    ang_ok("1-1a", Cc, B, D, 97); ang_ok("1-1", A, B, D, 83)
    f = F(100); f.circle(O0, 1); f.poly(A, B, Cc, D); ABCD(f, (A, B, Cc, D))
    f.angmark(A, B, D, "θ", .3); f.angmark(Cc, B, D, "97°", .3)
    it.append((f.svg(), [r"向かい合う角の和は $180^\circ$", r"$\theta=180^\circ-97^\circ$"], r"\theta=83^\circ"))
    A, B, Cc, D = C(114), C(215), C(330), C(45); Ee = add(D, mul(unit(sub(D, A)), .7))
    ang_ok("1-2a", B, A, Cc, 72); ang_ok("1-2", D, Cc, Ee, 72)
    f = F(100); f.circle(O0, 1); f.poly(A, B, Cc, D); f.seg(D, Ee); ABCD(f, (A, B, Cc, D)); f.name(Ee, "E", (1, .3))
    f.angmark(B, A, Cc, "72°", .3); f.angmark(D, Cc, Ee, "θ", .25)
    it.append((f.svg(), [r"外角 $\angle\mathrm{CDE}$ は，となりの内角 $\angle\mathrm{ADC}$ の", r"向かいの角 $\angle\mathrm{B}$ に等しい"],
               r"\theta=72^\circ", r"E は AD の延長上の点"))
    A, B, Cc, D = C(120), C(270), C(330), C(40)
    ang_ok("1-3a", Cc, B, D, 115); ang_ok("1-3b", B, A, D, 40); ang_ok("1-3c", A, B, D, 65); ang_ok("1-3", D, A, B, 75)
    f = F(100); f.circle(O0, 1); f.poly(A, B, Cc, D); f.seg(B, D, 1.3); ABCD(f, (A, B, Cc, D))
    f.angmark(Cc, B, D, "115°", .25); f.angmark(B, A, D, "40°", .45); f.angmark(D, A, B, "θ", .4)
    it.append((f.svg(), [r"$\angle\mathrm{A}=180^\circ-115^\circ=65^\circ$", r"$\triangle\mathrm{ABD}$ で $\theta=180^\circ-(65^\circ+40^\circ)$"],
               r"\theta=75^\circ"))
    # 2つの円（P，Q で交わる）。A，Q，D と B，P，C はそれぞれ一直線
    Q, Pp, A, B = C(45), C(-45), C(125), C(-95)
    c2 = P(1.25, 0); r2 = dist(c2, Q)
    def second(p, q):
        u = unit(sub(q, p)); w = sub(q, c2); t = -2*(u[0]*w[0] + u[1]*w[1]); return add(q, mul(u, t))
    D, Cc = second(A, Q), second(B, Pp)
    ang_ok("1-4a", A, B, Q, 70); ang_ok("1-4b", B, A, Pp, 85); ang_ok("1-4c", Pp, Q, Cc, 70); ang_ok("1-4", D, Q, Cc, 110)
    f = F(78); f.circle(O0, 1, 1.3); f.circle(c2, r2, 1.3)
    f.seg(A, B); f.seg(A, D); f.seg(B, Cc); f.seg(D, Cc); f.seg(Pp, Q, 1.2)
    f.out(A, "A"); f.out(B, "B"); f.out(Q, "Q", (-.3, 1)); f.out(Pp, "P", (-.3, -1)); f.out(D, "D", c2); f.out(Cc, "C", c2)
    f.angmark(A, B, Q, "70°", .35); f.angmark(B, A, Pp, "85°", .35); f.angmark(D, Q, Cc, "θ", .35)
    it.append((f.svg(), [r"四角形 ABPQ は円に内接するから", r"$\angle\mathrm{QPC}=\angle\mathrm{A}=70^\circ$（外角）",
                          r"四角形 QPCD も円に内接するから", r"$\theta=180^\circ-70^\circ$"], r"\theta=110^\circ",
               r"2つの円は P，Q で交わる。A，Q，D と B，P，C はそれぞれ一直線上"))
    return dict(title="その1　円に内接する四角形",
        point=r"円に内接する四角形では，<b>向かい合う角の和は $180^\circ$</b>。<br>"
              r"1つの<b>外角</b>は，そのとなりの内角の<b>向かいの角</b>に等しい。",
        lead=r"次の図で，角 $\theta$ を求めよ。", items=it)

# ---------- その2 四角形が円に内接する条件 ----------
def quad(al, be, ga, a, c):
    """∠A＝al，∠B＝be，∠C＝ga の四角形 ABCD（A 左上・B 左下・C 右下・D 右上）。BA＝a，BC＝c。"""
    B, Cc = P(0, 0), P(c, 0); A = P(a*math.cos(math.radians(be)), a*math.sin(math.radians(be)))
    dA = rot(unit(sub(B, A)), al); dC = rot(P(-1, 0), -ga)
    D = inter(A, add(A, dA), Cc, add(Cc, dC))
    ang_ok("quad A", A, B, D, al); ang_ok("quad B", B, A, Cc, be); ang_ok("quad C", Cc, B, D, ga)
    return A, B, Cc, D

def qfig(pts, scale=46):
    f = F(scale); f.poly(*pts)
    A, B, Cc, D = pts
    f.name(A, "A", (-.7, .7)); f.name(B, "B", (-.7, -.7)); f.name(Cc, "C", (.7, -.7)); f.name(D, "D", (.7, .7))
    return f

def page2():
    it = []
    pts = quad(95, 80, 85, 2.7, 3.4); A, B, Cc, D = pts
    f = qfig(pts); f.angmark(A, B, D, "95°", .4); f.angmark(Cc, B, D, "85°", .4)
    it.append((f.svg(), [r"$\angle\mathrm{A}+\angle\mathrm{C}=95^\circ+85^\circ=180^\circ$", r"向かい合う角の和が $180^\circ$"], r"\text{内接する}"))
    pts = quad(78, 88, 95, 2.8, 3.3); A, B, Cc, D = pts; Ee = add(Cc, P(.9, 0))
    ang_ok("2-2e", Cc, D, Ee, 85)
    f = qfig(pts); f.seg(Cc, Ee); f.name(Ee, "E", (1, -.4)); f.angmark(A, B, D, "78°", .4); f.angmark(Cc, D, Ee, "85°", .3)
    it.append((f.svg(), [r"外角 $\angle\mathrm{DCE}=85^\circ$，", r"向かいの角 $\angle\mathrm{A}=78^\circ$", r"等しくない（$\angle\mathrm{A}+\angle\mathrm{C}=173^\circ$）"],
               r"\text{内接しない}", r"E は BC の延長上の点"))
    pts = quad(93, 100, 87, 3.4*math.sin(math.radians(35))/math.sin(math.radians(45)), 3.4); A, B, Cc, D = pts
    ang_ok("2-3a", A, Cc, D, 48); ang_ok("2-3b", Cc, A, D, 52); ang_ok("2-3c", D, A, Cc, 80)
    f = qfig(pts); f.seg(A, Cc, 1.3); f.angmark(B, A, Cc, "100°", .35); f.angmark(A, Cc, D, "48°", .55); f.angmark(Cc, A, D, "52°", .55)
    it.append((f.svg(), [r"$\triangle\mathrm{ACD}$ で $\angle\mathrm{D}=180^\circ-(48^\circ+52^\circ)=80^\circ$",
                          r"$\angle\mathrm{B}+\angle\mathrm{D}=100^\circ+80^\circ=180^\circ$"], r"\text{内接する}"))
    pts = quad(85, 95, 85, 2.8, 3.3); A, B, Cc, D = pts
    f = qfig(pts); f.angmark(A, B, D, "85°", .4); f.angmark(Cc, B, D, "85°", .4)
    it.append((f.svg(), [r"$\angle\mathrm{A}+\angle\mathrm{C}=85^\circ+85^\circ=170^\circ$", r"$180^\circ$ にならない"], r"\text{内接しない}"))
    return dict(title="その2　四角形が円に内接する条件",
        point=r"次のどちらかが成り立てば，四角形は円に内接する。<br>"
              r"① 1組の<b>向かい合う角の和が $180^\circ$</b>　② 1つの<b>外角</b>が，そのとなりの内角の<b>向かいの角</b>に等しい",
        lead="次の四角形 ABCD は，円に内接するか。「内接する」か「内接しない」で答えよ。", items=it)

# ---------- その3 内接円と接線の長さ ----------
def incircle_fig(a, b, c, scale, names_=("L", "M", "N")):
    A, B, Cc = tri_sides(a, b, c); I = incenter(A, B, Cc); r = I[1]
    L, M, N = foot(I, B, Cc), foot(I, Cc, A), foot(I, A, B)
    ok("内接円 L", dist(I, L), r); ok("内接円 M", dist(I, M), r); ok("内接円 N", dist(I, N), r)
    f = F(scale); f.poly(A, B, Cc); f.circle(I, r, 1.3); f.dot(I, r=2)
    f.name(A, "A", (0, 1)); f.name(B, "B", (-1, -.5)); f.name(Cc, "C", (1, -.5))
    f.name(L, names_[0], (0, -1)); f.name(M, names_[1], sub(M, I)); f.name(N, names_[2], sub(N, I))
    for p in (L, M, N): f.dot(p, r=2)
    f.text(add(I, (0, 15/f.s)), "O", 13)
    return f, A, B, Cc, I, L, M, N

def page3():
    it = []
    f, A, B, Cc, I, L, M, N = incircle_fig(10, 7, 9, 20)
    ok("3-1 BN", dist(B, N), 6); ok("3-1 AN", dist(A, N), 3); ok("3-1", dist(A, Cc), 7)
    f.arc(B, N, "6", 1, .3); f.arc(N, A, "3", 1, .3); f.arc(B, Cc, "10", 1, .6)
    it.append((f.svg(), [r"$\mathrm{BL}=\mathrm{BN}=6$ より $\mathrm{LC}=10-6=4$", r"$\mathrm{CM}=\mathrm{CL}=4$，$\mathrm{AM}=\mathrm{AN}=3$", r"$\mathrm{AC}=3+4$"],
               r"\mathrm{AC}=7", r"AC の長さ"))
    f, A, B, Cc, I, L, M, N = incircle_fig(9, 8, 7, 22)
    ok("3-2", dist(A, N), 3)
    f.arc(A, B, "7", 1, .32); f.arc(Cc, A, "8", 1, .32); f.arc(B, Cc, "9", 1, .6)
    it.append((f.svg(), [r"$\mathrm{AN}=\mathrm{AM}=x$ とすると", r"$\mathrm{BL}=\mathrm{BN}=7-x$，$\mathrm{CL}=\mathrm{CM}=8-x$",
                          r"$\mathrm{BC}$ について $(7-x)+(8-x)=9$", r"$15-2x=9$"], r"\mathrm{AN}=3", r"AN の長さ"))
    f, A, B, Cc, I, L, M, N = incircle_fig(11, 8, 9, 18)
    ok("3-3", dist(B, L), 6)
    f.arc(A, B, "9", 1, .32); f.arc(Cc, A, "8", 1, .32); f.arc(B, Cc, "11", 1, .6)
    it.append((f.svg(), [r"$\mathrm{BL}=\mathrm{BN}=x$ とすると", r"$\mathrm{AN}=\mathrm{AM}=9-x$，$\mathrm{CL}=\mathrm{CM}=11-x$",
                          r"$\mathrm{AC}$ について $(9-x)+(11-x)=8$", r"$20-2x=8$"], r"\mathrm{BL}=6", r"BL の長さ"))
    f, A, B, Cc, I, L, M, N = incircle_fig(9, 6, 7, 22)
    ok("3-4a", dist(A, N), 2); ok("3-4b", dist(B, L), 5); ok("3-4c", dist(Cc, M), 4)
    f.lab(A, N, "2"); f.lab(B, L, "5"); f.lab(M, Cc, "4")
    it.append((f.svg(), [r"$\mathrm{AM}=\mathrm{AN}=2$，$\mathrm{BN}=\mathrm{BL}=5$，$\mathrm{CL}=\mathrm{CM}=4$",
                          r"周の長さ $=2\times(2+5+4)$"], r"22", r"$\mathrm{AN}=2$，$\mathrm{BL}=5$，$\mathrm{CM}=4$ のとき，△ABC の周の長さ"))
    return dict(title="その3　内接円と接線の長さ",
        point=r"円の外の1点から円に引いた2本の<b>接線の長さは等しい</b>。<br>"
              r"内接円では　$\mathrm{AN}=\mathrm{AM}$，$\mathrm{BN}=\mathrm{BL}$，$\mathrm{CL}=\mathrm{CM}$　→ わからない長さを $x$ とおいて，辺の長さの式を作る。",
        lead="円 O は △ABC の内接円で，L，M，N は接点である。次の長さを求めよ。", items=it)

# ---------- その4 直角三角形の内接円 ----------
def right_fig(a, b, c, scale, at):
    """at＝直角の頂点（"A" か "C"）。接点は BC 上 P，CA 上 Q，AB 上 R。"""
    A, B, Cc = tri_sides(a, b, c); I = incenter(A, B, Cc); r = I[1]
    Pp, Q, R = foot(I, B, Cc), foot(I, Cc, A), foot(I, A, B)
    f = F(scale); f.poly(A, B, Cc); f.circle(I, r, 1.3); f.dot(I, r=2)
    f.name(A, "A", (0, 1)) if at == "A" else f.name(A, "A", (.6, 1))
    f.name(B, "B", (-1, -.5)); f.name(Cc, "C", (1, -.5))
    f.name(Pp, "P", (0, -1)); f.name(Q, "Q", sub(Q, I)); f.name(R, "R", sub(R, I))
    for p in (Pp, Q, R): f.dot(p, r=2)
    f.text(add(I, (0, 15/f.s)), "O", 13)
    if at == "A": ang_ok("直角A", A, B, Cc, 90); f.right(A, B, Cc)
    else: ang_ok("直角C", Cc, A, B, 90); f.right(Cc, A, B)
    return f, A, B, Cc, I, r, Pp, Q, R

def page4():
    it = []
    f, A, B, Cc, I, r, Pp, Q, R = right_fig(10, 6, 8, 19, "A")
    ok("4-1 BP", dist(B, Pp), 6); ok("4-1", r, 2)
    f.arc(B, Pp, "6", 1, .3); f.arc(Pp, Cc, "4", 1, .3)
    it.append((f.svg(), [r"四角形 ORAQ は正方形なので $\mathrm{AR}=\mathrm{AQ}=r$", r"$\mathrm{AB}=6+r$，$\mathrm{AC}=4+r$，$\mathrm{BC}=10$",
                          r"三平方の定理より $(6+r)^2+(4+r)^2=10^2$", r"$r^2+10r-24=0$　$(r+12)(r-2)=0$", r"$r>0$ より"],
               r"r=2", r"円 O の半径 $r$（$\angle\mathrm{A}=90^\circ$）"))
    f, A, B, Cc, I, r, Pp, Q, R = right_fig(15, 8, 17, 12.5, "C")
    ok("4-2 BP", dist(B, Pp), 12); ok("4-2 r", r, 3)
    f.arc(B, Pp, "12", 1, .32); f.arc(Pp, Cc, "3", 1, .35)
    it.append((f.svg(), [r"$\mathrm{CQ}=\mathrm{CP}=3$，$\mathrm{AR}=\mathrm{AQ}=x$ とすると", r"$\mathrm{AB}=12+x$，$\mathrm{AC}=3+x$，$\mathrm{BC}=15$",
                          r"$15^2+(3+x)^2=(12+x)^2$", r"$234+6x=144+24x$　$x=5$"], r"\mathrm{AB}=17,\ \mathrm{AC}=8",
               r"AB，AC の長さ（$\angle\mathrm{C}=90^\circ$）"))
    f, A, B, Cc, I, r, Pp, Q, R = right_fig(13, 12, 5, 17, "A")
    ok("4-3", r, 2)
    f.arc(A, B, "5", 1, .6); f.arc(Cc, A, "12", 1, .32); f.arc(B, Cc, "13", 1, .32)
    it.append((f.svg(), [r"$\mathrm{AR}=\mathrm{AQ}=r$ だから", r"$\mathrm{BP}=\mathrm{BR}=5-r$，$\mathrm{CP}=\mathrm{CQ}=12-r$",
                          r"$\mathrm{BC}$ について $(5-r)+(12-r)=13$", r"$17-2r=13$"], r"r=2", r"円 O の半径 $r$（$\angle\mathrm{A}=90^\circ$）"))
    f, A, B, Cc, I, r, Pp, Q, R = right_fig(12, 5, 13, 15, "C")
    ok("4-4 r", r, 2); ok("4-4", dist(A, B)+dist(B, Cc)+dist(Cc, A), 30)
    f.arc(A, B, "13", 1, .32); f.seg(I, Pp, 1.2, dash=True); f.lab(I, Pp, "2", 1, .25)
    it.append((f.svg(), [r"$\mathrm{CP}=\mathrm{CQ}=2$（四角形 OPCQ は正方形）", r"$\mathrm{AQ}+\mathrm{BP}=\mathrm{AR}+\mathrm{BR}=\mathrm{AB}=13$",
                          r"周 $=\mathrm{AB}+(\mathrm{AQ}+\mathrm{BP})+(\mathrm{CQ}+\mathrm{CP})$", r"$=13+13+4$"], r"30",
               r"$\angle\mathrm{C}=90^\circ$，半径 $2$，$\mathrm{AB}=13$ のとき，△ABC の周の長さ"))
    return dict(title="その4　直角三角形の内接円",
        point=r"直角の頂点と内接円の2つの接点，中心 O でできる四角形は<b>正方形</b>（直角の頂点から接点までの長さ＝<b>半径</b>）。<br>"
              r"接線の長さが等しいことを使って辺を $x$ や $r$ で表し，<b>三平方の定理</b>か<b>辺の長さ</b>で式を作る。",
        lead="円 O は直角三角形 ABC の内接円で，P，Q，R は接点である。次の値を求めよ。", items=it)

def page_html(i, Pg):
    cells = ""
    for k, item in enumerate(Pg["items"]):
        fig, steps, a = item[:3]; extra = item[3] if len(item) > 3 else ""
        sol = ('<div class="sol">' + "".join(f"<div>{s}</div>" for s in steps) + '</div>') if E.ANS else ''
        cells += (f'<div class="cell"><div class="q"><span class="no">({k+1})</span>{extra}</div><div class="fig">{fig}</div>{sol}'
                  f'<div class="ans">答　<span class="v">{"$"+a+"$" if E.ANS else ""}</span></div></div>')
    t = f'数学A 円と四角形・内接円　{Pg["title"]}'
    nm = '<span style="color:#d40000;font-weight:600">【解答】</span>' if E.ANS else ('1年(　)組(　)番 名前(　　　　　　)' if i == 0 else '名前(　　　　　　)')
    return (f'<div class="page"><div class="hd"><div class="t">{t}</div><div class="n">{nm}</div></div>'
            f'<div class="pt"><span class="lb">ポイント</span>{Pg["point"]}</div><div class="lead">{Pg["lead"]}</div>'
            f'<div class="grid">{cells}</div><div class="foot">-{i+1}-</div></div>')

def doc(pages): return texdoc(E.CSS + '.sol>div{margin:1.4mm 0}', re.sub(r"\$(.+?)\$", lambda m: tex(m.group(1)), "".join(page_html(i, Pg) for i, Pg in enumerate(pages))))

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
