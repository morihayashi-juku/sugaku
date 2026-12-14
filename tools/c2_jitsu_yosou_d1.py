"""中2 実力テスト対策（2年・1月）大問1 小問集合の予想問題 ①〜④（A4 4ページ＝4回分）＋こたえ

  cd tools && python3 c2_jitsu_yosou_d1.py

- 形は過去の実力テスト（令和元〜5年度 2年・1月）の大問1と同じ：1ページに (1)〜(7) の小問＋(8) 作図。
- 中身は過去問の出方（計算・素因数分解・方程式・連立方程式・等式の変形・反比例・正多角形・作図）と、
  今年の範囲（令和8年度 2年・1月：1 計算・基本問題＝基本的な計算・円・平行線と角）に合わせた。
  どの回にも「円（おうぎ形）」と「角（平行線・多角形）」と「作図」を入れた。
- 答えは assert で確かめ、角の図は実際の角度で描く。作図の線はこたえだけ（.cons）に赤でかく。
- 出力：pdf/c2_jitsu_yosou_d1.pdf と c2_jitsu_yosou_d1_ans.pdf
"""
import math
from fractions import Fraction as F

import sympy as sp

from c2_jitsu_lib import A, W, Q, T, L, _arc, make_header, svg, dot, circle, perp_bis, arc_at, circ_x, run

TAG = "実力テスト対策　2年・1月"
header = make_header(TAG)
x, y, a, b = sp.symbols("x y a b")

# ================= 答えの確認 =================
assert 7 - (-4) * 3 == 19 and (-3) ** 2 - 2 ** 3 == 1
assert sp.expand(2 * (3 * x - y) - 3 * (x - 2 * y)) == 3 * x + 4 * y
assert sp.solve([2 * x + y - 7, x - 3 * y + 7], [x, y]) == {x: 2, y: 3}
assert 2 * 3 ** 2 * 5 == 90
assert 2 * sp.pi * 6 * F(120, 360) == 4 * sp.pi
assert 35 + 48 == 83
assert -8 + F(15, -3) == -13 and -2 ** 2 * (-3) + 4 == 16
assert sp.simplify(8 * x ** 2 * y / (4 * x) * 3 * y) == 6 * x * y ** 2
assert sp.solve(2 * a + 3 * b - 12, b) == [4 - 2 * a / 3]
assert F(-24, -6) == 4
assert sp.pi * 64 * F(45, 360) == 8 * sp.pi
assert 180 - 360 // 9 == 140
assert 5 - (-2) - 9 == -2 and F(-1, 2) * (-6) ** 2 == -18
assert sp.simplify((3 * x - 1) / 2 - (x - 3) / 4 - (5 * x + 1) / 4) == 0
assert sp.solve(sp.Rational(1, 5) * x - sp.Rational(3, 2) - (sp.Rational(7, 10) * x + sp.Rational(1, 2)), x) == [-4]
assert (6 * x ** 2 * y / (3 * x)).subs({x: 2, y: -3}) == -12
assert F(6, 18) * 360 == 120
assert 180 - (62 + 50) == 68
assert -6 * (-2) - 20 == -8 and F(18, -(3 ** 2)) * (-2) == 4
assert sp.simplify((-2 * a) ** 3 / (4 * a)) == -2 * a ** 2
assert sp.solve([y - (3 * x - 5), 2 * x + 3 * y - 7], [x, y]) == {x: 2, y: 1}
assert F(12 * 5, 3) == 20
assert F(24, 144) * 2 * 12 == 4
assert 1440 // 180 + 2 == 10


# ================= 図の部品 =================
def P(c, r, d):
    """c から角 d（度・上が正）の向きに r だけ進んだ点"""
    return (c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d)))


def angdeg(c, p):
    return math.degrees(math.atan2(-(p[1] - c[1]), p[0] - c[0]))


def amark(V, d1, d2, r, label, lr=None, cls="pl"):
    """V の角（d1 から d2 へ・反時計回り）に弧と文字"""
    while d2 < d1:
        d2 += 360
    s = _arc(V, r, d2, d1)
    m = (d1 + d2) / 2
    q = P(V, lr or r + 9, m)
    return s + T(q[0], q[1] + 4, label, cls)


def xmark(V, d1, d2, r, lr=None):
    return amark(V, d1, d2, r, '<tspan class="ax">x</tspan>', lr)


def inter(p1, d1, p2, d2):
    """p1 から向き d1、p2 から向き d2 の直線の交点（画面座標）"""
    u1 = (math.cos(math.radians(d1)), -math.sin(math.radians(d1)))
    u2 = (math.cos(math.radians(d2)), -math.sin(math.radians(d2)))
    den = u1[0] * u2[1] - u1[1] * u2[0]
    t = ((p2[0] - p1[0]) * u2[1] - (p2[1] - p1[1]) * u2[0]) / den
    return (p1[0] + u1[0] * t, p1[1] + u1[1] * t)


def lx(p1, p2, q1, q2):
    """2直線 p1p2・q1q2 の交点"""
    return inter(p1, angdeg(p1, p2), q1, angdeg(q1, q2))


def par_arrow(p, n=1):
    s = ""
    for i in range(n):
        x0 = p[0] + i * 5
        s += f'<path d="M{x0 - 3:.1f} {p[1] - 3:.1f} L{x0 + 1:.1f} {p[1]:.1f} L{x0 - 3:.1f} {p[1] + 3:.1f}" fill="none" stroke="#000" stroke-width="1"/>'
    return s


def chk(V, p, q, want):
    """図の角 ∠pVq が問題の数と合っているか"""
    got = abs((angdeg(V, p) - angdeg(V, q) + 180) % 360 - 180)
    assert abs(got - want) < 1e-6, (got, want)


def parallel_frame(w, y1, y2):
    s = L((6, y1), (w - 14, y1)) + L((6, y2), (w - 14, y2))
    s += par_arrow((w - 40, y1)) + par_arrow((w - 40, y2))
    s += T(w - 6, y1 + 4, '<tspan class="ax">ℓ</tspan>', "pl") + T(w - 6, y2 + 4, '<tspan class="ax">m</tspan>', "pl")
    return s


def kunoji_svg():
    """ℓ∥m、くの字：上 35°・下 48° → x＝83°"""
    w, y1, y2 = 220, 22, 122
    A_ = (40, y1)
    my = (y1 + y2) / 2                                    # 折れ点 P は ℓ と m のまん中の高さ
    Pp = (A_[0] + (my - y1) / math.tan(math.radians(35)), my)
    B_ = (Pp[0] - (y2 - my) / math.tan(math.radians(48)), y2)
    s = parallel_frame(w, y1, y2) + L(A_, Pp) + L(Pp, B_)
    s += amark(A_, -35, 0, 26, "35°", 38) + amark(B_, 0, 48, 24, "48°", 36)
    s += xmark(Pp, angdeg(Pp, B_), angdeg(Pp, A_), 12, 24)
    chk(Pp, A_, B_, 83)
    return svg(w, 140, s, 0, 0)


def tri_par_svg():
    """ℓ∥m、A は ℓ 上、B・C は m 上。ℓ と AB の角 62°、∠ACB＝50°、x＝∠BAC＝68°"""
    w, y1, y2 = 220, 20, 120
    A_ = (100, y1)
    B_ = inter(A_, 180 + 62, (0, y2), 0)
    C_ = inter(A_, 180 + 62 + 68, (0, y2), 0)
    s = parallel_frame(w, y1, y2) + L(A_, B_) + L(A_, C_)
    s += amark(A_, 180, 180 + 62, 22, "62°", 34) + amark(C_, angdeg(C_, A_), 180, 20, "50°", 32)
    s += xmark(A_, angdeg(A_, B_), angdeg(A_, C_), 14, 26)
    s += T(A_[0], A_[1] - 6, "A") + T(B_[0] - 2, B_[1] + 15, "B") + T(C_[0] + 2, C_[1] + 15, "C")
    chk(C_, A_, B_, 50)
    chk(A_, B_, C_, 68)
    return svg(w, 140, s, 0, -4)


# ---------- 作図 ----------
def tangent_svg():
    """円Oの周上の点Aを通る接線"""
    O_, R = (80, 80), 50
    A_ = P(O_, R, 25)
    s = circle(O_, R, "#000", 1.2) + dot(O_) + dot(A_) + T(O_[0] - 8, O_[1] + 14, "O") + T(A_[0] + 2, A_[1] - 8, "A")
    d = 26
    p1, p2 = P(A_, d, 25 + 180), P(A_, d, 25)
    c = L(O_, P(A_, 40, 25), 1.0, False, "#c00") + arc_at(A_, d, p1, 12) + arc_at(A_, d, p2, 12)
    pb, u, v = perp_bis(p1, p2, 34, 1.9, "#c00")
    c += pb
    return svg(200, 166, s + f'<g class="cons">{c}</g>', 0, -6)


def circum_svg():
    """3点A・B・Cを通る円の中心O"""
    O0, R0 = (100, 92), 64
    A_, B_, C_ = P(O0, R0, 205), P(O0, R0, -22), P(O0, R0, 105)
    s = dot(A_) + dot(B_) + dot(C_) + T(A_[0] - 8, A_[1] + 4, "A") + T(B_[0] + 8, B_[1] + 4, "B") + T(C_[0], C_[1] - 8, "C")
    c1, u1, v1 = perp_bis(A_, B_, 80, 1.0, "#c00")
    c2, u2, v2 = perp_bis(B_, C_, 70, 1.0, "#c00")
    O_ = lx(u1, v1, u2, v2)
    assert math.dist(O_, O0) < 1e-6
    R = math.dist(O_, A_)
    assert abs(math.dist(O_, B_) - R) < 1e-6 and abs(math.dist(O_, C_) - R) < 1e-6
    c = c1 + c2 + dot(O_, 2.6, "#c00") + T(O_[0] - 10, O_[1] + 4, "O") + circle(O_, R, "#c00", 0.8, True)
    return svg(210, 184, s + f'<g class="cons">{c}</g>', 0, 0)


def deg30_svg():
    """線分ABの点Aに、∠PAB＝30° となる半直線AP"""
    A_, B_ = (20, 140), (150, 140)
    s = L(A_, B_, 1.3) + dot(A_) + dot(B_) + T(A_[0] - 6, A_[1] + 15, "A") + T(B_[0] + 4, B_[1] + 15, "B")
    ab = math.dist(A_, B_)
    C_ = circ_x(A_, ab, B_, ab, True)
    c = arc_at(A_, ab, C_, 8) + arc_at(B_, ab, C_, 8) + L(A_, C_, 0.9, True, "#c00") + T(C_[0], C_[1] - 6, "C", "sm")
    r = 56
    X1, X2 = P(A_, r, 0), P(A_, r, 60)
    c += _arc(A_, r, 66, -6)
    Y = circ_x(X1, 48, X2, 48, True)
    Y = Y if math.dist(Y, A_) > r else circ_x(X1, 48, X2, 48, False)
    c += arc_at(X1, 48, Y, 9) + arc_at(X2, 48, Y, 9)
    Pp = P(A_, 160, 30)
    chk(A_, Y, B_, 30)
    c += L(A_, Pp, 1.2, False, "#c00") + T(Pp[0] + 2, Pp[1] - 4, "P")
    return svg(210, 160, s + f'<g class="cons">{c}</g>', 0, 0)


def center_svg():
    """円の中心Oを作図（円だけがかいてある）"""
    O_, R = (96, 84), 62
    s = circle(O_, R, "#000", 1.2)
    A_, B_, C_ = P(O_, R, 160), P(O_, R, 75), P(O_, R, -25)
    c1, u1, v1 = perp_bis(A_, B_, 62, 1.05, "#c00")
    c2, u2, v2 = perp_bis(B_, C_, 70, 1.05, "#c00")
    O2 = lx(u1, v1, u2, v2)
    assert math.dist(O2, O_) < 1e-6
    for u_, v_ in ((u1, v1), (u2, v2)):                     # 2本の垂直二等分線を O の先まで
        far = u_ if math.dist(u_, O_) > math.dist(v_, O_) else v_
        d_ = math.dist(far, O_)
        c1 += L(far, (O_[0] + (O_[0] - far[0]) * 40 / d_, O_[1] + (O_[1] - far[1]) * 40 / d_), 1.1, False, "#c00")
    c = L(A_, B_, 0.9, False, "#c00") + L(B_, C_, 0.9, False, "#c00") + c1 + c2 + dot(O_, 2.6, "#c00") + T(O_[0] + 10, O_[1] + 12, "O")
    return svg(200, 176, s + f'<g class="cons">{c}</g>', 0, -4)


# ================= ページ =================
def page(no, qs, q7, q8text, q8work, q8fig):
    c8 = ('<div class="q"><div class="flex"><div class="grow"><div class="qt"><span class="no">(8)</span>'
          f'{q8text}作図に用いた線は消さずに残しておくこと。</div>{W(q8work)}</div>'
          f'<div class="fig">{q8fig}</div></div></div>')
    return f"""<section class="page">{header(f"大問1　小問集合　予想問題{'①②③④'[no - 1]}")}
<div class="lead">次の(1)〜(8)の問いに答えなさい。</div>
<div class="grid2">{"".join(qs)}{q7}</div>
{c8}
</section>"""


def fig7(text, fig, work, ans):
    return ('<div class="q"><div class="qt"><span class="no">(7)</span>' + text + '</div>'
            f'<div class="flex"><div class="grow">{W(work)}</div><div class="fig">{fig}</div></div>'
            f'<div class="al">答　{ans}</div></div>')


def p1():
    qs = [Q("(1)", r"$7-(-4)\times3$ を計算しなさい。", W(r"$7+12$"), A("19"), 6),
          Q("(2)", r"$(-3)^2-2^3$ を計算しなさい。", W(r"$9-8$"), A("1"), 6),
          Q("(3)", r"$2(3x-y)-3(x-2y)$ を計算しなさい。", W(r"$6x-2y-3x+6y$"), A(r"$3x+4y$"), 6),
          Q("(4)", r"連立方程式 $\begin{cases}2x+y=7\\x-3y=-7\end{cases}$ を解きなさい。",
            W(r"上を3倍してたす　$6x+3y=21$、$x-3y=-7$<br>$7x=14$　$x=2$　$4+y=7$　$y=3$"), A(r"$x=2,\ y=3$"), 8),
          Q("(5)", "90を素因数分解しなさい。", W(r"$90=2\times45=2\times3\times15=2\times3\times3\times5$"), A(r"$2\times3^2\times5$"), 6),
          Q("(6)", "半径6cm、中心角120°のおうぎ形の弧の長さを求めなさい。ただし、円周率はπとする。",
            W(r"$2\pi\times6\times\dfrac{120}{360}=12\pi\times\dfrac13$"), A(r"$4\pi$ cm"), 6)]
    q7 = fig7(r"右の図で、$\ell\parallel m$ のとき、$\angle x$ の大きさを求めなさい。", kunoji_svg(),
              "折れ曲がった点を通り ℓ に平行な直線をひく。錯角で上が35°、下が48°<br>" + r"$\angle x=35^\circ+48^\circ$", A("83°", "w20"))
    return page(1, qs, q7, "右の図のように、円Oと、円周上の点Aがある。点Aを通る円Oの接線を、コンパスと定規を使って作図しなさい。",
                "円の接線は、接点を通る半径に垂直。<br>① 直線OAをひく。<br>② 点Aを通る直線OAの垂線をひく（Aを中心に円をかいて直線OAとの交点2つをとり、その2点の垂直二等分線をひく）。",
                tangent_svg())


def p2():
    qs = [Q("(1)", r"$-8+15\div(-3)$ を計算しなさい。", W(r"$-8-5$"), A("$-13$"), 6),
          Q("(2)", r"$-2^2\times(-3)+4$ を計算しなさい。", W(r"$-4\times(-3)+4=12+4$"), A("16"), 6),
          Q("(3)", r"$8x^2y\div4x\times3y$ を計算しなさい。", W(r"$\dfrac{8x^2y\times3y}{4x}$"), A(r"$6xy^2$"), 6),
          Q("(4)", r"等式 $2a+3b=12$ を $b$ について解きなさい。", W(r"$3b=-2a+12$　両辺を3でわる"),
            A(r"$b=-\dfrac23a+4$"), 6),
          Q("(5)", r"$y$ は $x$ に反比例し、$x=3$ のとき $y=-8$ である。$x=-6$ のときの $y$ の値を求めなさい。",
            W(r"$y=\dfrac ax$ に代入　$-8=\dfrac a3$　$a=-24$　$y=\dfrac{-24}{-6}$"), A("4"), 8),
          Q("(6)", "半径8cm、中心角45°のおうぎ形の面積を求めなさい。ただし、円周率はπとする。",
            W(r"$\pi\times8^2\times\dfrac{45}{360}=64\pi\times\dfrac18$"), A(r"$8\pi$ cm²"), 8)]
    q7 = Q("(7)", "正九角形の1つの内角の大きさを求めなさい。",
           W(r"外角は $360^\circ\div9=40^\circ$　内角 $180^\circ-40^\circ$<br>（内角の和 $180^\circ\times7=1260^\circ$、$1260^\circ\div9$ でもよい）"), A("140°", "w20"), 8)
    return page(2, qs, q7, "右の図のように、3点A、B、Cがある。3点A、B、Cを通る円の中心Oを、コンパスと定規を使って作図しなさい。",
                "円の中心は、A・B・Cから等しい距離にある。<br>① 線分ABの垂直二等分線をひく（A、Bから等しい距離の点）。<br>② 線分BCの垂直二等分線をひく。<br>③ ①と②の交点がO。",
                circum_svg())


def p3():
    qs = [Q("(1)", r"$5-(-2)-9$ を計算しなさい。", W(r"$5+2-9$"), A("$-2$"), 6),
          Q("(2)", r"$\left(-\dfrac12\right)\times(-6)^2$ を計算しなさい。", W(r"$-\dfrac12\times36$"), A("$-18$"), 6),
          Q("(3)", r"$\dfrac{3x-1}2-\dfrac{x-3}4$ を計算しなさい。", W(r"$\dfrac{2(3x-1)-(x-3)}4=\dfrac{6x-2-x+3}4$"), A(r"$\dfrac{5x+1}4$"), 8),
          Q("(4)", r"方程式 $0.2x-1.5=0.7x+0.5$ を解きなさい。", W(r"両辺を10倍　$2x-15=7x+5$　$-5x=20$"), A(r"$x=-4$"), 8),
          Q("(5)", r"$x=2$、$y=-3$ のとき、$6x^2y\div3x$ の値を求めなさい。", W(r"先に式を簡単にする　$2xy=2\times2\times(-3)$"), A("$-12$"), 6),
          Q("(6)", "半径9cm、弧の長さが6πcmのおうぎ形の中心角を求めなさい。",
            W(r"円周は $2\pi\times9=18\pi$　弧は円周の $\dfrac{6\pi}{18\pi}=\dfrac13$　$360^\circ\times\dfrac13$"), A("120°"), 8)]
    q7 = fig7(r"右の図で、$\ell\parallel m$ のとき、$\angle x$ の大きさを求めなさい。", tri_par_svg(),
              r"錯角で $\angle ABC=62^\circ$<br>△ABCで　$\angle x=180^\circ-(62^\circ+50^\circ)$", A("68°", "w20"))
    return page(3, qs, q7, "右の図のように、線分ABがある。∠PAB＝30° となる半直線APを、コンパスと定規を使って作図しなさい。",
                "① 線分ABを1辺とする正三角形ABCをかく（A、Bを中心に半径ABの円をかき、交点をCとする）。∠CAB＝60°。<br>② ∠CABの二等分線をひくと、60°÷2＝30°。",
                deg30_svg())


def p4():
    qs = [Q("(1)", r"$-6\times(-2)-20$ を計算しなさい。", W(r"$12-20$"), A("$-8$"), 6),
          Q("(2)", r"$18\div(-3^2)\times(-2)$ を計算しなさい。", W(r"$-3^2=-9$　$18\div(-9)\times(-2)=-2\times(-2)$"), A("4"), 6),
          Q("(3)", r"$(-2a)^3\div4a$ を計算しなさい。", W(r"$-8a^3\div4a=-\dfrac{8a^3}{4a}$"), A(r"$-2a^2$"), 6),
          Q("(4)", r"連立方程式 $\begin{cases}y=3x-5\\2x+3y=7\end{cases}$ を解きなさい。",
            W(r"上を下に代入　$2x+3(3x-5)=7$　$11x=22$　$x=2$<br>$y=6-5=1$"), A(r"$x=2,\ y=1$"), 8),
          Q("(5)", r"比例式 $x:12=5:3$ を解きなさい。", W(r"外側の積＝内側の積　$3x=60$"), A(r"$x=20$"), 6),
          Q("(6)", "半径12cm、面積が24πcm²のおうぎ形の弧の長さを求めなさい。",
            W(r"円の面積は $144\pi$　$\dfrac{24\pi}{144\pi}=\dfrac16$　中心角 $60^\circ$<br>弧 $2\pi\times12\times\dfrac16$"), A(r"$4\pi$ cm"), 8)]
    q7 = Q("(7)", "内角の和が1440°である多角形は何角形か答えなさい。",
           W(r"$n$ 角形の内角の和は $180^\circ\times(n-2)$　$180\times(n-2)=1440$　$n-2=8$"), A("十角形", "w20"), 8)
    return page(4, qs, q7, "右の図のように、円がある。この円の中心Oを、コンパスと定規を使って作図しなさい。",
                "円の中心は、弦の垂直二等分線の上にある。<br>① 円周上に3点をとり、2本の弦をひく。<br>② 2本の弦の垂直二等分線をそれぞれひく。<br>③ 交点がO。",
                center_svg())


def body():
    return p1() + p2() + p3() + p4()


JOBS = [("c2_jitsu_yosou_d1", body)]

if __name__ == "__main__":
    run(JOBS)
