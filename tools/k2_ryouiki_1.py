"""高2 数学Ⅱ 図形と方程式「不等式の表す領域」演習（12/18 金・A4 4ページ）
学校のプリント（最新数学Ⅱ 第3章 第3節 軌跡と領域 No.1〜3：例22・例題17・練習32・例23・練習33・例24）に合わせた演習。
その1 ＝ y＞mx＋n／y＜mx＋n（上側・下側、境界線を含む・含まない）
その2 ＝ ax＋by＋c＞0 を y＝… の形に変形してから（y の係数が負なら不等号の向きが逆）
その3 ＝ x＞a・y＜b など（右側・左側・上側・下側）
その4 ＝ 円 x²＋y²＝r² の内部・外部（☆ 中心が原点でない円）
各問に座標平面（マス目つき）。こたえでは領域を赤の斜線、境界線を実線（含む）・点線（含まない）でかき、答えのらんと途中式を書きこむ。
問題（pdf/k2_ryouiki_1.pdf）とこたえ（_ans.pdf）を同じレイアウトで出す。実行：cd tools && python3 k2_ryouiki_1.py
"""
import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from texlib import _dist  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "pdf"
NAME = "k2_ryouiki_1"
X, Y = sp.symbols("x y")
R = sp.Rational
LIM = 5          # 座標平面は -LIM〜LIM
U = 16           # 1目もり = 16px（SVG）
RED = "#d21f1f"


# ---------- 式の書き方 ----------
def coef_x(m, var="x"):
    """m·x の TeX（先頭用。符号つき）"""
    m = sp.nsimplify(m)
    if m == 0:
        return ""
    if m == 1:
        return var
    if m == -1:
        return "-" + var
    if m.q != 1:
        s = "-" if m < 0 else ""
        return f"{s}\\frac{{{abs(m.p)}}}{{{m.q}}}{var}"
    return f"{m}{var}"


def lin_tex(m, n):
    """mx + n の TeX"""
    m, n = sp.nsimplify(m), sp.nsimplify(n)
    s = coef_x(m)
    if n != 0 or not s:
        nn = num(n)
        if s:
            s += ("+" + nn) if n > 0 else nn
        else:
            s = nn
    return s


def num(v):
    v = sp.nsimplify(v)
    if v.q == 1:
        return str(v)
    s = "-" if v < 0 else ""
    return f"{s}\\frac{{{abs(v.p)}}}{{{v.q}}}"


OPS = {">": "\\gt ", "<": "\\lt ", ">=": "\\geqq ", "<=": "\\leqq "}
FLIP = {">": "<", "<": ">", ">=": "<=", "<=": ">="}


def M(s):
    return f"${s}$"


def ans(s, w=22):
    return f'<span class="ans" style="--w:{w}mm">{s}</span>'


# ---------- 図 ----------
def sx(x):
    return (x + LIM + 0.6) * U


def sy(y):
    return (LIM + 0.6 - y) * U


def hatch_segments(pred, step=0.42):
    """領域 pred(x,y) を 45°の斜線でぬる線分のリスト（座標の単位で）"""
    segs = []
    L = LIM
    c = -2 * L
    while c <= 2 * L:
        # 直線 y = x + c 上を x で調べる
        pts = []
        n = 400
        inside = False
        start = None
        for i in range(n + 1):
            x = -L + 2 * L * i / n
            y = x + c
            ok = -L <= y <= L and pred(x, y)
            if ok and not inside:
                start = (x, y)
                inside = True
            if (not ok or i == n) and inside:
                xe = x if ok else -L + 2 * L * (i - 1) / n
                segs.append((start, (xe, xe + c)))
                inside = False
        c += step
    return segs


def fig(spec=None, answer=False, always=False, size=50, label=None):
    W = (2 * LIM + 1.2) * U
    g = [f'<rect x="0" y="0" width="{W}" height="{W}" fill="#fff"/>']
    for i in range(-LIM, LIM + 1):
        if i == 0:
            continue
        g.append(f'<line x1="{sx(i)}" y1="{sy(-LIM)}" x2="{sx(i)}" y2="{sy(LIM)}" stroke="#d9d9d9" stroke-width="0.7"/>')
        g.append(f'<line x1="{sx(-LIM)}" y1="{sy(i)}" x2="{sx(LIM)}" y2="{sy(i)}" stroke="#d9d9d9" stroke-width="0.7"/>')
    # 軸
    g.append(f'<line x1="{sx(-LIM)}" y1="{sy(0)}" x2="{sx(LIM)+8}" y2="{sy(0)}" stroke="#000" stroke-width="1.1"/>')
    g.append(f'<line x1="{sx(0)}" y1="{sy(-LIM)}" x2="{sx(0)}" y2="{sy(LIM)-8}" stroke="#000" stroke-width="1.1"/>')
    g.append(f'<path d="M{sx(LIM)+8},{sy(0)} l-6,-3 l0,6 z"/>')
    g.append(f'<path d="M{sx(0)},{sy(LIM)-8} l-3,6 l6,0 z"/>')
    g.append(f'<text x="{sx(LIM)+4}" y="{sy(0)+12}" class="ax">x</text>')
    g.append(f'<text x="{sx(0)+5}" y="{sy(LIM)-2}" class="ax">y</text>')
    g.append(f'<text x="{sx(0)-9}" y="{sy(0)+10}" class="tk">O</text>')
    for i in range(-LIM, LIM + 1):
        if i == 0:
            continue
        g.append(f'<text x="{sx(i)}" y="{sy(0)+9}" class="tk" text-anchor="middle">{i}</text>')
        g.append(f'<text x="{sx(0)-3}" y="{sy(i)+3}" class="tk" text-anchor="end">{i}</text>')
    show = answer or always
    cls = "red" if not always else "ex"
    col = RED if not always else "#555"
    if spec and show:
        pred = spec["pred"]
        for (a, b) in hatch_segments(pred):
            g.append(f'<line x1="{sx(a[0]):.1f}" y1="{sy(a[1]):.1f}" x2="{sx(b[0]):.1f}" y2="{sy(b[1]):.1f}" stroke="{col}" stroke-width="0.8" stroke-opacity="0.75"/>')
        dash = ' stroke-dasharray="6,4"' if spec["strict"] else ""
        k = spec["kind"]
        if k == "line":
            m, n = float(spec["m"]), float(spec["n"])
            # 正方形の中の線分
            ps = []
            for x in (-LIM, LIM):
                y = m * x + n
                if -LIM <= y <= LIM:
                    ps.append((x, y))
            if m != 0:
                for y in (-LIM, LIM):
                    x = (y - n) / m
                    if -LIM <= x <= LIM:
                        ps.append((x, y))
            ps = sorted(set((round(a, 6), round(b, 6)) for a, b in ps))
            (x1, y1), (x2, y2) = ps[0], ps[-1]
            g.append(f'<line x1="{sx(x1)}" y1="{sy(y1)}" x2="{sx(x2)}" y2="{sy(y2)}" stroke="{col}" stroke-width="2"{dash}/>')
            for (px, py) in spec.get("pts", []):
                g.append(f'<circle cx="{sx(px)}" cy="{sy(py)}" r="2.6" fill="{col}"/>')
        elif k == "v":
            a = float(spec["a"])
            g.append(f'<line x1="{sx(a)}" y1="{sy(-LIM)}" x2="{sx(a)}" y2="{sy(LIM)}" stroke="{col}" stroke-width="2"{dash}/>')
        elif k == "h":
            b = float(spec["b"])
            g.append(f'<line x1="{sx(-LIM)}" y1="{sy(b)}" x2="{sx(LIM)}" y2="{sy(b)}" stroke="{col}" stroke-width="2"{dash}/>')
        elif k == "circle":
            a, b, r = float(spec["a"]), float(spec["b"]), float(spec["r"])
            g.append(f'<circle cx="{sx(a)}" cy="{sy(b)}" r="{r * U}" fill="none" stroke="{col}" stroke-width="2"{dash}/>')
            g.append(f'<circle cx="{sx(a)}" cy="{sy(b)}" r="2.4" fill="{col}"/>')
    svg = f'<svg class="{cls}" width="{size}mm" height="{size}mm" viewBox="0 0 {W} {W}">{"".join(g)}</svg>'
    if label:
        return f'<figure class="mf">{svg}<figcaption>{label}</figcaption></figure>'
    return svg


# ---------- 問題のデータ ----------
def ineq_pred(lhs, op):
    f = sp.lambdify((X, Y), lhs, "math")
    eps = 1e-9
    return {">": lambda x, y: f(x, y) > eps, "<": lambda x, y: f(x, y) < -eps,
            ">=": lambda x, y: f(x, y) >= -eps, "<=": lambda x, y: f(x, y) <= eps}[op]


def line_pts(m, n):
    """直線 y=mx+n 上の格子点を2つ（y切片と、近くのもう1点）"""
    cand = []
    for x in range(-LIM, LIM + 1):
        y = m * x + n
        if y == int(y) and -LIM <= y <= LIM:
            cand.append((x, int(y)))
    p0 = min(cand, key=lambda p: abs(p[0]))
    rest = [p for p in cand if abs(p[0] - p0[0]) >= 2] or [p for p in cand if p != p0]
    # x切片（y=0）があれば優先、なければ p0 から近い点
    zero = [p for p in rest if p[1] == 0]
    p1 = zero[0] if zero else min(rest, key=lambda p: abs(p[0] - p0[0]))
    return [p0, p1]


def line_item(m, n, op):
    """y op mx+n"""
    m, n = R(m), R(n)
    lhs = Y - (m * X + n)
    side = "上側" if op in (">", ">=") else "下側"
    strict = op in (">", "<")
    pts = line_pts(m, n)
    spec = dict(kind="line", m=m, n=n, strict=strict, pred=ineq_pred(lhs, op), pts=pts)
    return dict(q=f"y{OPS[op]}{lin_tex(m, n)}", line=f"y={lin_tex(m, n)}", side=side,
                inc="含まない" if strict else "含む", spec=spec, pts=pts)


def general_item(a, b, c, op):
    """a x + b y + c op 0 を y について解く"""
    lhs = a * X + b * Y + c
    q = sp.latex(lhs).replace(" ", "") + OPS[op] + "0"
    q = f"{poly_tex(a, b, c)}{OPS[op]}0"
    # 変形の途中式
    rhs = -a * X - c
    step1 = f"{coef_x(R(b), 'y')}{OPS[op]}{lin_tex(-a, -c)}"
    op2 = op if b > 0 else FLIP[op]
    m, n = R(-a, b), R(-c, b)
    it = line_item(m, n, op2)
    steps = [step1]
    if b != 1:
        if b < 0:
            steps.append(f"\\div({b})\\ \\text{{（向きが逆）}}")
        else:
            steps.append(f"\\div {b}")
        steps.append(it["q"])
    # SymPy で同じ領域か確かめる
    for (x0, y0) in [(0.3, 4.1), (-2.2, -3.7), (3.3, 0.4), (-4.1, 2.9)]:
        assert ineq_pred(lhs, op)(x0, y0) == it["spec"]["pred"](x0, y0)
    it.update(q=q, steps=steps, ytex=it["q"])
    return it


def poly_tex(a, b, c):
    s = ""
    for k, t in ((a, "x"), (b, "y")):
        if k == 0:
            continue
        body = coef_x(R(k), t)
        if s and not body.startswith("-"):
            s += "+"
        s += body
    if c:
        s += ("+" if c > 0 else "") + str(c)
    return s


def axis_item(a, b, c, op):
    """a x + c op 0（b=0）または b y + c op 0（a=0）"""
    if b == 0:
        v, k, co = "x", "v", a
    else:
        v, k, co = "y", "h", b
    q = f"{poly_tex(a, b, c)}{OPS[op]}0" if c != 0 or co != 1 else f"{v}{OPS[op]}0"
    op2 = op if co > 0 else FLIP[op]
    val = R(-c, co)
    final = f"{v}{OPS[op2]}{num(val)}"
    steps = []
    if not (co == 1 and True):
        pass
    if co != 1:
        steps.append(f"{coef_x(R(co), v)}{OPS[op]}{num(-c)}")
        if co != 1:
            steps.append((f"\\div({co})" if co < 0 else f"\\div {co}") + ("\\ \\text{（向きが逆）}" if co < 0 else ""))
    steps.append(final)
    strict = op2 in (">", "<")
    if k == "v":
        side = "右側" if op2 in (">", ">=") else "左側"
        spec = dict(kind="v", a=val, strict=strict, pred=ineq_pred(a * X + c, op))
    else:
        side = "上側" if op2 in (">", ">=") else "下側"
        spec = dict(kind="h", b=val, strict=strict, pred=ineq_pred(b * Y + c, op))
    return dict(q=q, line=f"{v}={num(val)}", side=side, inc="含まない" if strict else "含む",
                spec=spec, steps=steps if len(steps) > 1 else [], ytex=final)


def simple_axis(v, op, val):
    """x op a などそのままの形"""
    it = axis_item(1 if v == "x" else 0, 1 if v == "y" else 0, -val, op)
    it["q"] = f"{v}{OPS[op]}{val}"
    it["steps"] = []
    return it


def circle_item(a, b, r2, op):
    lhs = (X - a) ** 2 + (Y - b) ** 2 - r2
    r = sp.sqrt(r2)
    assert r.is_integer
    xs = "x^2" if a == 0 else f"(x{'-' if a > 0 else '+'}{abs(a)})^2"
    ys = "y^2" if b == 0 else f"(y{'-' if b > 0 else '+'}{abs(b)})^2"
    q = f"{xs}+{ys}{OPS[op]}{r2}"
    strict = op in (">", "<")
    side = "内部" if op in ("<", "<=") else "外部"
    spec = dict(kind="circle", a=a, b=b, r=r, strict=strict, pred=ineq_pred(lhs, op))
    cen = "原点" if (a, b) == (0, 0) else f"点 $({a},\\,{b})$"
    return dict(q=q, line=f"{xs}+{ys}={r2}", side=side, inc="含まない" if strict else "含む",
                spec=spec, steps=[], cen=cen, r=int(r))


# ---------- 問題の並べ方 ----------
def cell(no, it, kind):
    """1問ぶん：問題 → 図（左）＋答えのらん・途中式（右）"""
    if kind == "line":
        a1 = f"直線 {M(it['line'])} の<br>{ans(it['side'], 20)}"
        w = (f"{M(it['q'][0] + ('＞' if '>' in it['q'][:3] else ''))}" if False else "")
        w = f"通る点：{M(f'({it['pts'][0][0]},\\,{it['pts'][0][1]})')}・{M(f'({it['pts'][1][0]},\\,{it['pts'][1][1]})')}<br>"
        w += ("「＞・≧」なら上側" if it["side"] == "上側" else "「＜・≦」なら下側")
        w += "<br>" + ("＝がない → 点線" if it["inc"] == "含まない" else "＝がある → 実線")
    elif kind == "general":
        a1 = f"{ans(M(it['ytex']), 30)}<br>直線の {ans(it['side'], 16)}"
        w = "<br>".join(M(s) for s in it["steps"])
        w += f"<br>通る点：{M(f'({it['pts'][0][0]},\\,{it['pts'][0][1]})')}・{M(f'({it['pts'][1][0]},\\,{it['pts'][1][1]})')}"
    elif kind == "axis":
        a1 = (f"{ans(M(it['ytex']), 22)}<br>" if it["steps"] else "") + f"直線 {ans(M(it['line']), 16) if it['steps'] else M(it['line'])} の<br>{ans(it['side'], 20)}"
        w = "<br>".join(M(s) for s in it["steps"]) if it["steps"] else ""
        if it["side"] in ("右側", "左側"):
            w += ("<br>" if w else "") + ("x が大きい → 右側" if it["side"] == "右側" else "x が小さい → 左側")
        else:
            w += ("<br>" if w else "") + ("y が大きい → 上側" if it["side"] == "上側" else "y が小さい → 下側")
    else:  # circle
        a1 = f"中心 {ans(it['cen'], 16)}<br>半径 {ans(M(it['r']), 10)}<br>円の {ans(it['side'], 16)}"
        w = ("「＜・≦」→ 内部" if it["side"] == "内部" else "「＞・≧」→ 外部")
    a2 = f"境界線を<br>{ans(it['inc'], 20)}"
    return f"""<div class="it"><div class="q"><span class="no">({no})</span>{M(it['q'])}</div>
<div class="row">{fig(it['spec'], answer=True)}<div class="side"><div class="work">{w}</div><div class="a">{a1}<br>{a2}</div></div></div></div>"""


def grid(items):
    return f'<div class="grid2">{"".join(items)}</div>'


TAG = ""  # 練習2 などのとき "練習2 "


def header(no, title):
    return f"""<div class="hd"><div class="ht"><span class="tag">数学Ⅱ 不等式の表す領域 {TAG}その{no}</span>{title}<span class="key">解答</span></div>
<div class="nm">名前（　　　　　　　　）</div></div>"""


GUIDE = '<div class="guide">図の中に、境界線をかいて、領域を斜線でぬろう。境界線を含むときは<b>実線</b>、含まないときは<b>点線</b>。</div>'


def page1(items=None):
    items = items or [line_item(1, 1, ">"), line_item(2, -3, "<"), line_item(-1, 2, ">="),
             line_item(3, 0, "<="), line_item(-2, 4, ">"), line_item(R(1, 2), -1, "<=")]
    ex1 = line_item(1, 2, ">")
    ex2 = line_item(1, 2, "<=")
    cells = [cell(i + 1, it, "line") for i, it in enumerate(items)]
    return f"""<section class="page">
{header(1, "直線の上側・下側")}
<div class="box"><div class="bx"><div>
<b>ポイント</b>　直線 $y=mx+n$ を $\\ell$ とすると<br>
・$y\\gt mx+n$ の表す領域 → 直線 $\\ell$ の<b>上側</b><br>
・$y\\lt mx+n$ の表す領域 → 直線 $\\ell$ の<b>下側</b><br>
・$\\geqq,\\ \\leqq$（＝がある）→ 境界線を<b>含む</b>（<b>実線</b>）<br>
・$\\gt,\\ \\lt$（＝がない）→ 境界線を<b>含まない</b>（<b>点線</b>）<br>
<span class="note">かき方：① 境界線の直線をかく（2点をとる）→ ② 上側か下側かを決めて斜線 → ③ 「含む・含まない」を書く</span>
</div><div class="mini">{fig(ex1['spec'], always=True, size=30, label='y＞x＋2：上側・点線')}{fig(ex2['spec'], always=True, size=30, label='y≦x＋2：下側・実線')}</div></div></div>
{GUIDE}
<h3><span class="sn">1</span>次の不等式の表す領域を図示せよ。</h3>
{grid(cells)}
</section>"""


def page2(items=None):
    items = items or [general_item(1, 1, -3, "<"), general_item(2, -1, 4, ">"), general_item(1, 2, -4, ">="),
             general_item(3, -1, -3, "<="), general_item(2, 3, 6, "<"), general_item(1, -2, 2, ">")]
    cells = [cell(i + 1, it, "general") for i, it in enumerate(items)]
    return f"""<section class="page">
{header(2, "y＝… の形に変形してから")}
<div class="box"><b>ポイント</b>　$ax+by+c\\gt 0$ のような形は、まず <b>$y$ について解いて</b> $y\\gt\\cdots$ や $y\\lt\\cdots$ の形にする。<br>
例：$2x+3y-6\\gt 0$ → $3y\\gt -2x+6$ → $y\\gt -\\frac{{2}}{{3}}x+2$ → 直線 $y=-\\frac{{2}}{{3}}x+2$ の<b>上側</b>（境界線を含まない）<br>
<span class="caution">注意</span>　$y$ の係数が<b>マイナス</b>のときは、両辺をマイナスの数でわるので<b>不等号の向きが逆</b>になる。<br>
例：$x-y+1\\gt 0$ → $-y\\gt -x-1$ → $y\\lt x+1$ → 直線 $y=x+1$ の<b>下側</b></div>
{GUIDE}
<h3><span class="sn">2</span>次の不等式を $y$ について解き、表す領域を図示せよ。</h3>
{grid(cells)}
</section>"""


def page3(items=None):
    items = items or [simple_axis("x", ">", 2), simple_axis("x", "<=", -1), simple_axis("y", "<", 2),
             axis_item(0, 2, 6, ">="), axis_item(1, 0, -4, ">="), axis_item(3, 0, 6, "<")]
    ex1 = simple_axis("x", ">", 1)
    ex2 = simple_axis("y", "<=", -1)
    cells = [cell(i + 1, it, "axis") for i, it in enumerate(items)]
    return f"""<section class="page">
{header(3, "x＞a・y＜b の表す領域")}
<div class="box"><div class="bx"><div>
<b>ポイント</b><br>
・$x\\gt a$ → 直線 $x=a$（$y$軸に平行）の<b>右側</b>　／　$x\\lt a$ → <b>左側</b><br>
・$y\\gt b$ → 直線 $y=b$（$x$軸に平行）の<b>上側</b>　／　$y\\lt b$ → <b>下側</b><br>
・$x+2\\leqq0$ や $2y+8\\geqq0$ は、まず $x\\leqq-2$、$y\\geqq-4$ の形にする。<br>
・境界線は、＝があれば<b>実線（含む）</b>、なければ<b>点線（含まない）</b>。
</div><div class="mini">{fig(ex1['spec'], always=True, size=30, label='x＞1：右側・点線')}{fig(ex2['spec'], always=True, size=30, label='y≦−1：下側・実線')}</div></div></div>
{GUIDE}
<h3><span class="sn">3</span>次の不等式の表す領域を図示せよ。</h3>
{grid(cells)}
</section>"""


def page4(items=None):
    items = items or [circle_item(0, 0, 4, "<"), circle_item(0, 0, 9, ">="), circle_item(0, 0, 16, "<="),
             circle_item(0, 0, 1, ">"), circle_item(1, 2, 4, "<"), circle_item(-2, 0, 9, ">=")]
    ex1 = circle_item(0, 0, 9, "<")
    ex2 = circle_item(0, 0, 9, ">=")
    cells = [cell(i + 1, it, "circle") for i, it in enumerate(items)]
    cells[4] = cells[4].replace('<span class="no">(5)</span>', '<span class="no">(5)☆</span>')
    cells[5] = cells[5].replace('<span class="no">(6)</span>', '<span class="no">(6)☆</span>')
    return f"""<section class="page">
{header(4, "円の内部・外部")}
<div class="box"><div class="bx"><div>
<b>ポイント</b>　円 $x^2+y^2=r^2$（中心 O、半径 $r$）について<br>
・$x^2+y^2\\lt r^2$ → 円の<b>内部</b>（原点からの距離が $r$ より小さい点）<br>
・$x^2+y^2\\gt r^2$ → 円の<b>外部</b>（原点からの距離が $r$ より大きい点）<br>
・$\\leqq,\\ \\geqq$ なら境界線の円を<b>含む（実線）</b>、$\\lt,\\ \\gt$ なら<b>含まない（点線）</b>。<br>
<span class="note">☆ 中心が原点でない円 $(x-a)^2+(y-b)^2\\lt r^2$ も同じ（中心 $(a,\\,b)$、半径 $r$ の円の内部）。</span>
</div><div class="mini">{fig(ex1['spec'], always=True, size=30, label='x²＋y²＜9：内部・点線')}{fig(ex2['spec'], always=True, size=30, label='x²＋y²≧9：外部・実線')}</div></div></div>
{GUIDE}
<h3><span class="sn">4</span>次の不等式の表す領域を図示せよ。</h3>
{grid(cells)}
</section>"""


KATEX = _dist()
CSS = """
@page { size: A4; margin: 0; }
body { margin:0; font-family: "Noto Sans CJK JP", sans-serif; font-size: 10pt; color:#111; }
.page { width:210mm; height:297mm; box-sizing:border-box; padding:9mm 11mm; page-break-after: always; overflow:hidden; display:flex; flex-direction:column; }
.hd { border-bottom: 2px solid #333; padding-bottom: 1.5mm; margin-bottom: 2.5mm; display:flex; justify-content:space-between; align-items:flex-end; }
.ht { font-size: 13.5pt; font-weight: 700; white-space:nowrap; }
.tag { display:inline-block; font-size:9pt; background:#333; color:#fff; padding:1px 7px; margin-right:6px; border-radius:3px; vertical-align:middle; }
.key { display:inline-block; font-size:9pt; border:1.5px solid #c00; color:#c00; padding:0 6px; margin-left:8px; border-radius:3px; vertical-align:middle; }
.nm { font-size: 10pt; white-space:nowrap; }
.box { border: 1.3px solid #555; border-radius: 4px; padding: 1.8mm 3.5mm; background:#f7f7f7; line-height:1.75; font-size:9.8pt; }
.bx { display:flex; justify-content:space-between; align-items:center; gap:3mm; }
.mini { display:flex; gap:2mm; flex-shrink:0; }
.mf { margin:0; text-align:center; } .mf figcaption { font-size:8pt; font-weight:700; }
.note { font-size: 8.8pt; color:#444; }
.caution { display:inline-block; background:#333; color:#fff; font-size:8.5pt; padding:0 4px; border-radius:2px; }
.guide { font-size: 9pt; margin: 1.5mm 0 0 1mm; color:#333; }
h3 { font-size: 10.8pt; margin: 2mm 0 1.5mm; font-weight:700; }
.sn { display:inline-block; width:6mm; height:6mm; line-height:6mm; text-align:center; background:#333; color:#fff; border-radius:3px; margin-right:2mm; font-size:10pt; }
.grid2 { flex:1; min-height:0; display:grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); grid-auto-rows: 1fr; gap: 1.5mm 5mm; }
.it { border: 1px solid #bbb; border-radius: 3px; padding: 1.2mm 2mm; display:flex; flex-direction:column; min-width:0; min-height:0; }
.q { font-size: 11pt; }
.q .katex { font-size: 1.15em; }
.no { margin-right: 2mm; }
.row { display:flex; gap: 2.5mm; align-items:flex-start; margin-top: 1mm; flex:1; }
.side { flex:1; display:flex; flex-direction:column; min-width:0; height:100%; }
.a { margin-top:auto; line-height:2.0; font-size: 9.6pt; }
.ans { color:#c00; font-weight:700; border-bottom: 1px solid #c00; padding: 0 2px; }
.ans .katex { color:#c00; }
.work { color:#c33; font-size: 8.6pt; line-height:1.7; }
svg text { font-family: "Noto Sans CJK JP", sans-serif; }
.ax { font-family: "KaTeX_Math", serif; font-style: italic; font-size: 11px; }
.tk { font-size: 7px; fill:#555; }
.lb { font-size: 11px; fill:#222; font-weight:700; }
svg.ex .lb { font-size: 12px; }
.mondai .ans, .mondai .ans .katex { color: transparent !important; border-bottom-color:#333; }
.mondai .ans { display:inline-block; width:var(--w,22mm); height:1.35em; overflow:hidden; white-space:nowrap; vertical-align:bottom; }
.mondai .work { visibility: hidden; }
.mondai svg.red line[stroke="#d21f1f"], .mondai svg.red circle[fill="#d21f1f"], .mondai svg.red circle[stroke="#d21f1f"] { display:none; }
.mondai .key { display:none; }
"""


def make_html():
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{KATEX}/katex.min.css">
<script src="file://{KATEX}/katex.min.js"></script>
<script src="file://{KATEX}/contrib/auto-render.min.js"></script>
<style>{CSS}</style></head><body class="__MODE__">
{page1()}{page2()}{page3()}{page4()}
<script>
renderMathInElement(document.body, {{delimiters:[{{left:"$", right:"$", display:false}}], throwOnError:true}});
document.body.setAttribute("data-done","1");
</script>
</body></html>"""


def render(name=NAME):
    from playwright.sync_api import sync_playwright

    html = make_html()
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for mode, fname in [("mondai", f"{name}.pdf"), ("kaitou", f"{name}_ans.pdf")]:
            hp = pathlib.Path(f"/tmp/{name}_{mode}.html")
            hp.write_text(html.replace("__MODE__", mode), encoding="utf-8")
            pg = br.new_page()
            pg.goto(f"file://{hp.resolve()}")
            pg.wait_for_selector("body[data-done]")
            pg.evaluate("document.fonts.ready")
            info = pg.evaluate("""(()=>{const its=[...document.querySelectorAll('.it')];
              const over=its.filter(e=>e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1).map(e=>e.querySelector('.q').innerText.slice(0,14));
              const pages=[...document.querySelectorAll('.page')].map(p=>p.scrollHeight>p.clientHeight+1);
              return {over, pages};})()""")
            print(mode, "はみ出し:", info["over"], "ページあふれ:", info["pages"])
            pg.pdf(path=str(OUT / fname), format="A4", print_background=True, prefer_css_page_size=True)
            pg.close()
        br.close()


if __name__ == "__main__":
    render()
