"""中3 円周角の定理の利用① 円と相似（4ページ）＋こたえ（問題に赤で書き込んだ形）

  cd tools && python3 c3_en_souji1.py

- 中3前半（12/17 木）。円周角の定理 A・B・C（角度を求める）の次。1回1テーマでじっくり。
  その1＝相似な三角形を見つける（等しい角の組を2つ・理由・∽）
  その2＝相似を使って長さを求める（交わる2つの弦／円の外の点から引いた2本の直線）
  その3＝相似の証明の穴うめ（円周角と対頂角／等しい弧と円周角）
  その4＝証明を書く＋その証明を使って長さ（☆＝チャレンジ）
- 見た目と部品は c3_en_shuukaku.py（A）にそろえる。図は長さ（cm）の座標で作り、
  図に書いた長さは座標と照らし合わせて確かめる（EF.side(val=…)）。等しい角の印・相似の対応も座標で確かめる（EF.pair・sim）。
- 出力：pdf/c3_en_souji1.pdf と c3_en_souji1_ans.pdf
"""
import math
from fractions import Fraction as Fr

from c3_en_shuukaku import CSS as BASE_CSS, A, S, T, X_, st
from texlib import doc, write_pdfs

FILE = "c3_en_souji1"
RED = "#c8102e"


def ANG(n):
    return T(r"\angle\mathrm{%s}" % n)


def TRI(n):
    return f"△{S(n)}"


# ---------- 図 ----------
class EF:
    """円と点。点は cm の座標 (x, y)（y は上向き）。円は中心 c・半径 R。
    円周上の点は on(名前, 角度) で置く。"""

    def __init__(self, R, c=(0.0, 0.0)):
        self.R, self.c = float(R), c
        self.p, self.on_c = {}, set()
        self.segs, self.marks, self.sides, self.lab = [], [], [], {}
        self.center_dot = False

    # --- 点を置く ---
    def on(self, name, deg):
        t = math.radians(deg)
        self.p[name] = (self.c[0] + self.R * math.cos(t), self.c[1] + self.R * math.sin(t))
        self.on_c.add(name)
        return self

    def pt(self, name, xy, on_circle=False):
        self.p[name] = (float(xy[0]), float(xy[1]))
        if on_circle:
            assert abs(self.dist_c(name) - self.R) < 1e-9, name
            self.on_c.add(name)
        return self

    def dist_c(self, n):
        return math.hypot(self.p[n][0] - self.c[0], self.p[n][1] - self.c[1])

    def inter(self, name, a, b, c, d):
        """直線 ab と cd の交点"""
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = self.p[a], self.p[b], self.p[c], self.p[d]
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
        self.p[name] = (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
        return self

    # --- 線・印 ---
    def seg(self, *names):
        for s_ in names:
            self.segs.append((s_[0], s_[1]))
        return self

    def dist(self, a, b):
        (x1, y1), (x2, y2) = self.p[a], self.p[b]
        return math.hypot(x1 - x2, y1 - y2)

    def angle(self, v, a, b):
        (vx, vy), (ax, ay), (bx, by) = self.p[v], self.p[a], self.p[b]
        u1, u2 = (ax - vx, ay - vy), (bx - vx, by - vy)
        c = (u1[0] * u2[0] + u1[1] * u2[1]) / (math.hypot(*u1) * math.hypot(*u2))
        return math.degrees(math.acos(max(-1, min(1, c))))

    def mark(self, v, a, b, n=1, red=True, r=3.4):
        """∠avb に n 本の弧（red＝こたえだけに赤で出す）"""
        self.marks.append((v, a, b, n, red, r))
        return self

    def pair(self, ang1, ang2, n=1, red=True, r1=3.4, r2=3.4):
        """等しい角の組。座標で等しいことを確かめて、同じ印をつける。ang は 'PAC'（まん中が頂点）"""
        a1 = self.angle(ang1[1], ang1[0], ang1[2])
        a2 = self.angle(ang2[1], ang2[0], ang2[2])
        assert abs(a1 - a2) < 1e-6, (ang1, ang2, a1, a2)
        self.mark(ang1[1], ang1[0], ang1[2], n, red, r1)
        if ang2 != ang1:
            self.mark(ang2[1], ang2[0], ang2[2], n, red, r2)
        return self

    def side(self, a, b, text, val=None, sign=1, off=2.6, at=None, away=None):
        """a–b の長さを書く。val があれば座標の長さと確かめる。sign で線のどちらがわかを決める
        （away＝点の名前：その点と反対がわに書く）"""
        if val is not None:
            assert abs(self.dist(a, b) - float(val)) < 1e-6, (a, b, val, self.dist(a, b))
        self.sides.append((a, b, str(text), sign, off, at, away))
        return self

    def label(self, **kw):
        self.lab.update(kw)
        return self

    # --- SVG ---
    def svg(self, ans, maxw=62, maxh=48):
        xs = [q[0] for q in self.p.values()] + [self.c[0] - self.R, self.c[0] + self.R]
        ys = [q[1] for q in self.p.values()] + [self.c[1] - self.R, self.c[1] + self.R]
        pad = 5.5
        s = min((maxw - 2 * pad) / (max(xs) - min(xs)), (maxh - 2 * pad) / (max(ys) - min(ys)))
        W = (max(xs) - min(xs)) * s + 2 * pad
        H = (max(ys) - min(ys)) * s + 2 * pad
        X = lambda q: pad + (q[0] - min(xs)) * s
        Y = lambda q: pad + (max(ys) - q[1]) * s
        o = [f'<svg class=fig width="{W:.1f}mm" height="{H:.1f}mm" viewBox="0 0 {W:.1f} {H:.1f}">',
             f'<circle cx="{X(self.c):.2f}" cy="{Y(self.c):.2f}" r="{self.R * s:.2f}" fill="none" stroke="#111" stroke-width=".4"/>']
        for a, b in self.segs:
            o.append(f'<line x1="{X(self.p[a]):.2f}" y1="{Y(self.p[a]):.2f}" x2="{X(self.p[b]):.2f}" y2="{Y(self.p[b]):.2f}" '
                     f'stroke="#111" stroke-width=".35" stroke-linecap="round"/>')
        for v, a, b, n, red, r in self.marks:
            if red and not ans:
                continue
            col = RED if red else "#111"
            vx, vy = X(self.p[v]), Y(self.p[v])
            t1 = math.atan2(Y(self.p[a]) - vy, X(self.p[a]) - vx)
            t2 = math.atan2(Y(self.p[b]) - vy, X(self.p[b]) - vx)
            dd = (t2 - t1 + math.pi) % (2 * math.pi) - math.pi
            for i in range(n):
                rr = r + i * .9
                o.append(f'<path d="M{vx + rr * math.cos(t1):.2f},{vy + rr * math.sin(t1):.2f} A{rr},{rr} 0 0 {1 if dd > 0 else 0} '
                         f'{vx + rr * math.cos(t1 + dd):.2f},{vy + rr * math.sin(t1 + dd):.2f}" fill="none" stroke="{col}" stroke-width=".35"/>')
        # 頂点の文字
        nb = {}
        for a, b in self.segs:
            nb.setdefault(a, []).append(b)
            nb.setdefault(b, []).append(a)
            for k in self.p:                       # 線の途中にある点（交点など）は両はしの向きを見る
                if k in (a, b):
                    continue
                (x1, y1), (x2, y2), (x0, y0) = self.p[a], self.p[b], self.p[k]
                cr = (x2 - x1) * (y0 - y1) - (y2 - y1) * (x0 - x1)
                dt = (x0 - x1) * (x2 - x1) + (y0 - y1) * (y2 - y1)
                if abs(cr) < 1e-7 * (1 + self.dist(a, b)) and 0 < dt < self.dist(a, b) ** 2:
                    nb.setdefault(k, []).extend([a, b])
        for k, q in self.p.items():
            o.append(f'<circle cx="{X(q):.2f}" cy="{Y(q):.2f}" r=".55" fill="#111"/>')
            if k in self.lab:
                dx, dy = self.lab[k]
            elif k in self.on_c:
                ux, uy = q[0] - self.c[0], q[1] - self.c[1]
                L = math.hypot(ux, uy)
                dx, dy = ux / L * 3.4, -uy / L * 3.4
            else:
                # 線のあいだのいちばん広いすき間に置く
                ts = sorted(math.atan2(Y(self.p[t]) - Y(q), X(self.p[t]) - X(q)) for t in nb.get(k, []))
                if not ts:
                    dx, dy = -2.4, 3
                else:
                    best, mid = -1, 0
                    marked = []
                    for v, a, b, *_ in self.marks:
                        if v == k:
                            t1 = math.atan2(Y(self.p[a]) - Y(q), X(self.p[a]) - X(q))
                            t2 = math.atan2(Y(self.p[b]) - Y(q), X(self.p[b]) - X(q))
                            marked.append((t1, (t2 - t1 + math.pi) % (2 * math.pi) - math.pi))

                    def inside(m):
                        return any(0 < ((m - t1) * (1 if dd > 0 else -1)) % (2 * math.pi) < abs(dd) for t1, dd in marked)
                    for i, t in enumerate(ts):
                        nxt = ts[(i + 1) % len(ts)] + (2 * math.pi if i == len(ts) - 1 else 0)
                        gap = (nxt - t) * (.3 if inside((t + nxt) / 2) else 1)
                        if gap > best:
                            best, mid = gap, (t + nxt) / 2
                    dx, dy = 3.4 * math.cos(mid), 3.4 * math.sin(mid)
            o.append(f'<text x="{X(q) + dx:.2f}" y="{Y(q) + dy + 1.2:.2f}" text-anchor="middle" font-size="3.5" font-family="KaTeX_Main">{k}</text>')
        # 長さ
        cx, cy = X(self.c), Y(self.c)
        for a, b, text, sign, off, at, away in self.sides:
            ax, ay, bx, by = X(self.p[a]), Y(self.p[a]), X(self.p[b]), Y(self.p[b])
            mx, my = (ax + bx) / 2, (ay + by) / 2
            nx, ny = -(by - ay), bx - ax
            L = math.hypot(nx, ny)
            nx, ny = nx / L, ny / L
            rx, ry = (X(self.p[away]), Y(self.p[away])) if away else (cx, cy)
            if (mx + nx - rx) ** 2 + (my + ny - ry) ** 2 < (mx - rx) ** 2 + (my - ry) ** 2:   # 円の中心（away の点）から遠いがわが +
                nx, ny = -nx, -ny
            hw = len(text) * .9 + 1.0
            d = off + abs(nx) * hw * .7
            tx, ty = mx + nx * d * sign, my + ny * d * sign + 1.2
            if at:
                tx, ty = mx + at[0], my + at[1] + 1.2
            if text in ("x", "y"):
                body = f'<tspan font-family="KaTeX_Math" font-style="italic" font-size="3.8">{text}</tspan>'
            else:
                body = text
            o.append(f'<text x="{tx:.2f}" y="{ty:.2f}" text-anchor="middle" font-size="3.3" font-family="KaTeX_Main">{body}</text>')
        o.append("</svg>")
        return "".join(o)


def sim(f, t1, t2):
    """△t1∽△t2（頂点は対応する順）を座標で確かめる：3つの角が等しく、辺の比が一定"""
    for i in range(3):
        a1 = f.angle(t1[i], t1[i - 1], t1[(i + 1) % 3])
        a2 = f.angle(t2[i], t2[i - 1], t2[(i + 1) % 3])
        assert abs(a1 - a2) < 1e-6, (t1, t2, i, a1, a2)
    k = [f.dist(t1[i], t1[(i + 1) % 3]) / f.dist(t2[i], t2[(i + 1) % 3]) for i in range(3)]
    assert max(k) - min(k) < 1e-6, (t1, t2, k)
    return k[0]


def chord_through(f, P, n1, a, n2, b, turn=1):
    """点 P（円の中）を通る弦 n1n2。P から n1 まで a、n2 まで b（a·b＝R²−OP²）。turn で向きを選ぶ"""
    px, py = f.p[P][0] - f.c[0], f.p[P][1] - f.c[1]
    e = math.hypot(px, py)
    assert abs(f.R ** 2 - e ** 2 - a * b) < 1e-9, ("方べき", a, b)
    al = math.acos((b - a) / (2 * e))
    ph = math.atan2(py, px) + turn * al
    u = (math.cos(ph), math.sin(ph))
    f.pt(n1, (f.p[P][0] + a * u[0], f.p[P][1] + a * u[1]), True)
    f.pt(n2, (f.p[P][0] - b * u[0], f.p[P][1] - b * u[1]), True)
    return f


def secant(f, P, n1, a, n2, b, turn=1):
    """円の外の点 P から引いた直線が、円と n1（近い・P から a）、n2（遠い・P から b）で交わる"""
    px, py = f.p[P][0] - f.c[0], f.p[P][1] - f.c[1]
    e = math.hypot(px, py)
    assert abs(e ** 2 - f.R ** 2 - a * b) < 1e-9, ("方べき", a, b)
    al = math.acos(-(a + b) / (2 * e))
    ph = math.atan2(py, px) + turn * al
    u = (math.cos(ph), math.sin(ph))
    f.pt(n1, (f.p[P][0] + a * u[0], f.p[P][1] + a * u[1]), True)
    f.pt(n2, (f.p[P][0] + b * u[0], f.p[P][1] + b * u[1]), True)
    return f


def inner_P(R, power, deg):
    """円の中の点 P（中心から √(R²−power)、角度 deg）"""
    e = math.sqrt(R * R - power)
    t = math.radians(deg)
    return (e * math.cos(t), e * math.sin(t))


def outer_P(R, power, deg):
    e = math.sqrt(R * R + power)
    t = math.radians(deg)
    return (e * math.cos(t), e * math.sin(t))


# ---------- 図をつくる ----------
def fig_chords1():
    """弦 AB と CD が P で交わる（その1(1)・その3(1)）"""
    return (EF(1).on("A", 160).on("B", 315).on("C", 228).on("D", 45).inter("P", "A", "B", "C", "D")
            .seg("AB", "CD", "AC", "DB"))


def fig_chords2():
    """弦 AC と BD が E で交わる（その1(2)・その4 問1）"""
    return (EF(1).on("A", 118).on("B", 208).on("C", 318).on("D", 25).inter("E", "A", "C", "B", "D")
            .seg("AC", "BD", "AB", "DC"))


def fig_secant1():
    """円の外の点 P から2本（その1(3)）"""
    f = EF(3).pt("P", outer_P(3, 24, 180))
    secant(f, "P", "A", 3, "B", 8, turn=-1)
    secant(f, "P", "C", 4, "D", 6, turn=1)
    return f.seg("PB", "PD", "BC", "DA")


def fig_bisect1():
    """弧 BD＝弧 DC、AD と BC の交点 E（その1(4)・その3(2)）"""
    return (EF(1).on("A", 105).on("B", 205).on("C", 335).on("D", 270).inter("E", "A", "D", "B", "C")
            .seg("AB", "AC", "BC", "AD", "BD"))


# ---------- その1 相似な三角形を見つける ----------
def p1():
    q = []
    f = fig_chords1()
    f.pair("PAC", "PDB", 1).pair("APC", "DPB", 2, r1=2.6, r2=2.6)
    sim(f, "PAC", "PDB")
    q.append(dict(f=f, cond=f"弦 {S('AB')} と {S('CD')} が点 {S('P')} で交わる",
                  given="PAC", rows=[("PAC", "PDB", "弧BCの円周角"), ("APC", "DPB", "対頂角")], ans="PDB"))
    f = fig_chords2()
    f.pair("BAE", "CDE", 1).pair("AEB", "DEC", 2, r1=2.6, r2=2.6)
    sim(f, "ABE", "DCE")
    q.append(dict(f=f, cond=f"弦 {S('AC')} と {S('BD')} が点 {S('E')} で交わる",
                  given="ABE", rows=[("BAE", "CDE", "弧BCの円周角"), ("AEB", "DEC", "対頂角")], ans="DCE"))
    f = fig_secant1()
    f.pair("PBC", "PDA", 1, r1=4.5, r2=4.5).mark("P", "B", "D", 2, r=5.5)
    sim(f, "PBC", "PDA")
    q.append(dict(f=f, cond=f"円の外の点 {S('P')} から2本の直線をひく",
                  given="PBC", rows=[("PBC", "PDA", "弧ACの円周角"), ("BPC", "DPA", "共通")], ans="PDA"))
    f = fig_bisect1()
    f.pair("BAD", "EAC", 1, r1=6, r2=5).pair("ADB", "ACE", 2, r1=5, r2=4.5)
    sim(f, "ABD", "AEC")
    assert abs(f.dist("B", "D") - f.dist("D", "C")) < 1e-9          # 弧BD＝弧DC（弦が等しい）
    q.append(dict(f=f, cond=f"弧 {S('BD')}＝弧 {S('DC')}，{S('E')} は {S('AD')} と {S('BC')} の交点",
                  given="ABD", rows=[("BAD", "EAC", "等しい弧の円周角"), ("ADB", "ACE", "弧ABの円周角")], ans="AEC",
                  head="A"))
    return q


def bl(content, w, cls="bl"):
    return f"<span class={cls} style='width:{w}mm'>{A(content)}</span>"


def p1_cell(i, d, ans):
    rows = ""
    for k, (x1, x2, why) in enumerate(d["rows"]):
        rows += (f"<div class=fr><span class=k>等しい角{'①②'[k]}</span>{T(r'\angle')}{bl(S(x1), 13)}＝{T(r'\angle')}{bl(S(x2), 13)}"
                 f"<span class=why>（{bl(why, 30)}）</span></div>")
    h = d.get("head", "")
    last = f"<div class=fr><span class=k>相似</span>{TRI(d['given'])} ∽ △{h and S(h)}{bl(S(d['ans'][len(h):]), 16 if h else 19)}</div>"
    return (f"<div class=cell><div class=tx><span class=no>({i + 1})</span><div>{d['cond']}<br>"
            f"{TRI(d['given'])} と相似な三角形は？</div></div>"
            f"<div class=fg>{d['f'].svg(ans, 76, 60)}</div><div class=wk></div><div class=frs>{rows}{last}</div></div>")


# ---------- その2 長さ ----------
def p2():
    q = []
    # (1) 弦 AB・CD が P で交わる：PA=4, PB=6, PC=3, PD=x → 8
    R = 5.8
    f = EF(R).pt("P", inner_P(R, 24, 200))
    chord_through(f, "P", "A", 4, "B", 6, turn=1)
    chord_through(f, "P", "C", 3, "D", 8, turn=-1)
    f.seg("AB", "CD", "AC", "DB")
    f.side("P", "A", "4", 4, away="C").side("P", "B", "6", 6, away="D").side("P", "C", "3", 3, away="A").side("P", "D", "x", 8, away="B")
    sim(f, "PAC", "PDB")
    assert Fr(4 * 6, 3) == 8
    q.append(dict(f=f, cond=f"弦 {S('AB')}，{S('CD')} の交点 {S('P')}<br><span class=hint>ヒント：{TRI('PAC')}∽{TRI('PDB')}</span>",
                  ans=("x", "8"), why=[f"{TRI('PAC')}∽{TRI('PDB')} より", f"{S('PA')}：{S('PD')}＝{S('PC')}：{S('PB')}",
                                       T("4:x=3:6"), T("3x=24")]))
    # (2) 弦 AC・BD が E で交わる：AE=5, CE=6, BE=10, DE=x → 3
    R = 6.5
    f = EF(R).pt("E", inner_P(R, 30, 330))
    chord_through(f, "E", "A", 5, "C", 6, turn=1)
    chord_through(f, "E", "B", 10, "D", 3, turn=-1)
    f.seg("AC", "BD", "AB", "DC")
    f.side("E", "A", "5", 5, away="B").side("E", "C", "6", 6, away="D").side("E", "B", "10", 10, away="A").side("E", "D", "x", 3, away="C")
    sim(f, "ABE", "DCE")
    assert Fr(5 * 6, 10) == 3
    q.append(dict(f=f, cond=f"弦 {S('AC')}，{S('BD')} の交点 {S('E')}",
                  ans=("x", "3"), why=[f"{TRI('ABE')}∽{TRI('DCE')} より", f"{S('AE')}：{S('DE')}＝{S('BE')}：{S('CE')}",
                                       T("5:x=10:6"), T("10x=30")]))
    # (3) 外の点 P：PA=3, AB=5, PC=4, CD=x → PD=6, x=2
    R = 3
    f = EF(R).pt("P", outer_P(R, 24, 180))
    secant(f, "P", "A", 3, "B", 8, turn=-1)
    secant(f, "P", "C", 4, "D", 6, turn=1)
    f.seg("PB", "PD", "BC", "DA")
    f.side("P", "A", "3", 3, sign=-1).side("A", "B", "5", 5, sign=-1).side("P", "C", "4", 4).side("C", "D", "x", 2)
    sim(f, "PBC", "PDA")
    assert Fr(8 * 3, 4) - 4 == 2
    q.append(dict(f=f, cond=f"円の外の点 {S('P')}<br><span class=hint>ヒント：{S('PB')}＝3＋5＝8</span>",
                  ans=("x", "2"), why=[f"{TRI('PBC')}∽{TRI('PDA')} より", f"{S('PB')}：{S('PD')}＝{S('PC')}：{S('PA')}",
                                       f"{T(r'8:\mathrm{PD}=4:3')} → {S('PD')}＝6", T("x=6-4")]))
    # (4) 外の点 P：PA=4, AB=x, PC=5, CD=3 → PD=8, PB=10, x=6
    R = 4
    f = EF(R).pt("P", outer_P(R, 40, 180))
    secant(f, "P", "A", 4, "B", 10, turn=-1)
    secant(f, "P", "C", 5, "D", 8, turn=1)
    f.seg("PB", "PD", "BC", "DA")
    f.side("P", "A", "4", 4, sign=-1).side("A", "B", "x", 6, sign=-1).side("P", "C", "5", 5).side("C", "D", "3", 3)
    sim(f, "PBC", "PDA")
    assert Fr(5 * 8, 4) - 4 == 6
    q.append(dict(f=f, cond=f"円の外の点 {S('P')}",
                  ans=("x", "6"), why=[f"{TRI('PBC')}∽{TRI('PDA')} より", f"{S('PB')}：{S('PD')}＝{S('PC')}：{S('PA')}",
                                       f"{S('PD')}＝5＋3＝8　{T(r'\mathrm{PB}:8=5:4')}", f"{S('PB')}＝10　{T('x=10-4')}"]))
    return q


def ln(body, w=26, label=""):
    return f"<div class=ln style='width:{w}mm'>{label}{A(body)}</div>"


def p2_cell(i, d, ans):
    name, val = d["ans"]
    return (f"<div class=cell><div class=tx><span class=no>({i + 1})</span><div>{d['cond']}</div></div>"
            f"<div class=fg>{d['f'].svg(ans, 76, 60)}</div><div class=wk>{st(*d['why'])}</div>"
            f"<div class=lns>{ln(val + 'cm', 26, T(name) + '＝')}</div></div>")


# ---------- その3 証明の穴うめ ----------
def p3():
    f1 = fig_chords1()
    f1.pair("PAC", "PDB", 1).pair("APC", "DPB", 2, r1=2.6, r2=2.6)
    sim(f1, "PAC", "PDB")
    f2 = fig_bisect1()
    f2.pair("BAD", "EAC", 1, r1=6, r2=5).pair("ADB", "ACE", 2, r1=5, r2=4.5)
    sim(f2, "ABD", "AEC")
    pr1 = [f"{TRI('PAC')} と {TRI('PDB')} において，",
           f"弧 {bl(S('BC'), 12)} に対する円周角は等しいから，",
           f"　{ANG('PAC')}＝{T(r'\angle')}{bl(S('PDB'), 14)}　…①",
           f"{bl('対頂角', 18)} は等しいから，",
           f"　{ANG('APC')}＝{T(r'\angle')}{bl(S('DPB'), 14)}　…②",
           f"①，②より，{bl('2組の角がそれぞれ等しい', 52)} から，",
           f"　{TRI('PAC')}∽△{bl(S('PDB'), 16)}"]
    pr2 = [f"{TRI('ABD')} と {TRI('AEC')} において，",
           f"{bl('仮定', 13)} より，弧 {S('BD')}＝弧 {S('DC')}",
           f"等しい弧に対する {bl('円周角', 18)} は等しいから，",
           f"　{ANG('BAD')}＝{T(r'\angle')}{bl(S('EAC'), 14)}　…①",
           f"弧 {bl(S('AB'), 12)} に対する円周角は等しいから，",
           f"　{ANG('ADB')}＝{T(r'\angle')}{bl(S('ACE'), 14)}　…②",
           f"①，②より，{bl('2組の角がそれぞれ等しい', 52)} から，",
           f"　{TRI('ABD')}∽△{bl(S('AEC'), 16)}"]
    return [(f1, f"弦 {S('AB')} と {S('CD')} が点 {S('P')} で交わっています。{TRI('PAC')}∽{TRI('PDB')} を証明しなさい。", pr1),
            (f2, f"{S('A')}，{S('B')}，{S('C')}，{S('D')} は円周上の点で，弧 {S('BD')}＝弧 {S('DC')} です。"
                 f"{S('AD')} と {S('BC')} の交点を {S('E')} とするとき，{TRI('ABD')}∽{TRI('AEC')} を証明しなさい。", pr2)]


# ---------- その4 証明を書く・長さ・☆ ----------
def fig_p4_len():
    """問2：AE=4, BE=6, DE=2, CE=x → 3"""
    R = 4.1
    f = EF(R).pt("E", inner_P(R, 12, 340))
    chord_through(f, "E", "A", 4, "C", 3, turn=1)
    chord_through(f, "E", "B", 6, "D", 2, turn=-1)
    f.seg("AC", "BD", "AB", "DC")
    f.side("E", "A", "4", 4, away="B").side("E", "B", "6", 6, away="A").side("E", "D", "2", 2, away="C").side("E", "C", "x", 3, away="D")
    sim(f, "ABE", "DCE")
    assert Fr(6 * 2, 4) == 3
    return f


def fig_star():
    """☆：弧BD＝弧DC、AB=6, AC=8, AE=4 → AD=12（AE·AD＝AB·AC）"""
    A2 = 2 * math.acos(Fr(4 * 14, 2 * 6 * 8))          # 角の二等分線の長さ AE＝2·AB·AC·cos(A/2)/(AB+AC)＝4
    a0 = math.radians(-90) - A2 / 2                   # AD を真下に向ける
    Bp = (6 * math.cos(a0), 6 * math.sin(a0))
    Cp = (8 * math.cos(a0 + A2), 8 * math.sin(a0 + A2))
    # 外接円（A＝原点）
    d = 2 * (Bp[0] * Cp[1] - Bp[1] * Cp[0])
    b2, c2 = Bp[0] ** 2 + Bp[1] ** 2, Cp[0] ** 2 + Cp[1] ** 2
    ctr = ((Cp[1] * b2 - Bp[1] * c2) / d, (Bp[0] * c2 - Cp[0] * b2) / d)
    R = math.hypot(*ctr)
    f = EF(R, ctr).pt("A", (0, 0), True).pt("B", Bp, True).pt("C", Cp, True)
    f.pt("D", (0, -12), True)                         # AD＝12 が円周上にあることを確かめる
    f.inter("E", "A", "D", "B", "C")
    assert abs(f.dist("B", "D") - f.dist("D", "C")) < 1e-9
    f.seg("AB", "AC", "BC", "AD", "BD")
    f.side("A", "B", "6", 6, sign=-1).side("A", "C", "8", 8).side("A", "E", "4", 4, sign=-1, at=(2.6, -3.5))
    sim(f, "ABD", "AEC")
    assert Fr(6 * 8, 4) == 12
    return f


def p4_proof_ans():
    return [f"{TRI('ABE')} と {TRI('DCE')} において，",
            "弧 " + S("BC") + " に対する円周角は等しいから，",
            f"　{ANG('BAE')}＝{ANG('CDE')}　…①",
            "対頂角は等しいから，",
            f"　{ANG('AEB')}＝{ANG('DEC')}　…②",
            "①，②より，2組の角がそれぞれ等しいから，",
            f"　{TRI('ABE')}∽{TRI('DCE')}"]


# ---------- 紙面 ----------
CSS = BASE_CSS + """
.tip { font-size: 9.5pt; line-height: 1.7; }
.big { font-size: 10.2pt; }
.c2 .fg { margin-top: .5mm; }
.frs { flex: none; font-size: 9.6pt; }
.fr { display: flex; align-items: flex-end; white-space: nowrap; height: 7.2mm; }
.fr .k { font-size: 8.4pt; width: 15mm; flex: none; color: #444; }
.fr .why { margin-left: .6mm; }
.bl { display: inline-flex; justify-content: center; align-items: flex-end; border-bottom: .7pt solid #111; height: 6mm;
      margin: 0 .6mm; padding-bottom: .4mm; font-size: 9.2pt; white-space: nowrap; }
.hint { font-size: 8.8pt; color: #333; }
.pq { display: flex; gap: 4mm; flex: 1; min-height: 0; border-top: .4pt solid #ccc; padding-top: 2mm; }
.pq .lft { flex: 1; min-width: 0; }
.stm { display: flex; font-size: 10pt; line-height: 1.6; margin-bottom: 1.5mm; }
.pq3 { flex: 1; min-height: 0; border-top: .4pt solid #ccc; padding-top: 2mm; display: flex; flex-direction: column; }
.pq3 .row { display: flex; justify-content: space-between; align-items: flex-start; flex: 1; margin-top: 2mm; }
.pf .l { height: 10mm !important; }
.pf { font-family: 'Noto Serif CJK JP', serif; font-size: 10.6pt; }
.pf .l { height: 9mm; display: flex; align-items: flex-end; white-space: nowrap; }
.pf .bl { font-family: 'Noto Sans CJK JP', sans-serif; font-size: 10pt; height: 7mm; }
.frame { border: .8pt solid #111; border-radius: 1mm; height: 84mm; padding: 2mm 4mm; margin-top: 1mm; }
.frame .pl { font-family: 'Noto Serif CJK JP', serif; font-size: 10.6pt; line-height: 2.1; }
.p4b { display: grid; grid-template-columns: 1fr 1fr; column-gap: 5mm; flex: 1; min-height: 0; margin-top: 2mm; }
.flow { font-size: 9pt; line-height: 1.6; }
"""


def head(no, title, ans):
    kai = "<span class=kai>【解答】</span>" if ans else ""
    return (f"<div class=head><b>中3数学 円と相似 その{no}</b><span class=sub>{title}</span>{kai}"
            f"<span class=nm>名前 <span class=u></span></span></div>")


def tipfig():
    f = fig_chords1()
    f.pair("PAC", "PDB", 1, red=False, r1=3, r2=3).pair("APC", "DPB", 2, red=False, r1=2.3, r2=2.3)
    return f.svg(True, 48, 38)


def wrap(ans, inner):
    return f"<div class='page{'' if ans else ' hide'}'>{inner}</div>"


def page1(ans):
    tip = ("<b>円の中の相似な三角形の見つけ方</b><br>"
           "① <b>同じ弧に対する円周角</b>は等しい　② <b>対頂角</b>（または<b>共通な角</b>）は等しい<br>"
           "→ <b>2組の角がそれぞれ等しい</b>ので相似。"
           f"「{TRI('PAC')}∽{TRI('PDB')}」は，<b>対応する頂点を同じ順</b>に書く（P↔P，A↔D，C↔B）。")
    cells = "".join(p1_cell(i, d, ans) for i, d in enumerate(p1()))
    return wrap(ans, f"{head(1, '相似な三角形を見つける', ans)}<div class=tip><div>{tip}</div>{tipfig()}</div>"
                     f"<div class=big>等しい角の組を2つ書き，相似な三角形を答えなさい。図にも同じ印をつけよう。</div>"
                     f"<div class='grid c2'>{cells}</div>")


def page2(ans):
    tip = ("<b>相似を使って長さを求める</b><br>① 相似な三角形を見つける　② <b>対応する辺の比</b>で比例式をつくる　"
           f"③ {T('a:b=c:d')} なら {T('ad=bc')}<br>"
           f"円の外の点 {S('P')} から引いた直線では，{S('PB')}＝{S('PA')}＋{S('AB')} のように<b>点 P からの長さ</b>を使う。")
    cells = "".join(p2_cell(i, d, ans) for i, d in enumerate(p2()))
    return wrap(ans, f"{head(2, '相似を使って長さを求める', ans)}<div class=tip><div>{tip}</div></div>"
                     f"<div class=big>次の図で，{X_} の値を求めなさい。（長さの単位は cm）</div>"
                     f"<div class='grid c2'>{cells}</div>")


def page3(ans):
    tip = ("<b>円と相似の証明の流れ</b><br>"
           "△□ と △□ において，→ 等しい角①（<b>仮定</b>・<b>円周角の定理</b>）→ 等しい角②（円周角・対頂角・共通な角）<br>"
           "→ ①，②より，<b>2組の角がそれぞれ等しい</b>から，→ △□∽△□（対応する頂点の順に）")
    body = ""
    for k, (f, stm, lines) in enumerate(p3()):
        pf = "".join(f"<div class=l>{l}</div>" for l in lines)
        body += (f"<div class=pq3><div class=stm><span class=no>({k + 1})</span><div>{stm}</div></div>"
                 f"<div class=row><div class=pf>{pf}</div><div class=fg>{f.svg(ans, 72, 66)}</div></div></div>")
    return wrap(ans, f"{head(3, '相似の証明（穴うめ）', ans)}<div class=tip><div>{tip}</div></div>"
                     f"<div class=big>空らんにあてはまることばや記号を書いて，証明を完成させなさい。</div>{body}")


def page4(ans):
    f1 = fig_chords2()
    f1.pair("BAE", "CDE", 1).pair("AEB", "DEC", 2, r1=2.6, r2=2.6)
    sim(f1, "ABE", "DCE")
    proof = "".join(f"<div class=pl>{A(l)}</div>" for l in p4_proof_ans())
    f2, f3 = fig_p4_len(), fig_star()
    flow = ("<b>書き方の型</b><br>△□ と △□ において，<br>（理由）から，∠□＝∠□ …①<br>（理由）から，∠□＝∠□ …②<br>"
            "①，②より，2組の角がそれぞれ等しいから，<br>△□∽△□")
    q1 = (f"<div class=pq style='flex:none'><div class=lft><div class=stm><span class=no>問1</span>"
          f"<div>弦 {S('AC')} と {S('BD')} が点 {S('E')} で交わっています。{TRI('ABE')}∽{TRI('DCE')} を証明しなさい。</div></div>"
          f"<div class=frame>{proof}</div></div>"
          f"<div style='flex:none;width:52mm'><div class=fg>{f1.svg(ans, 50, 42)}</div><div class=flow>{flow}</div></div></div>")
    q2 = (f"<div class=cell><div class=tx><span class=no>問2</span><div>問1と同じように，弦 {S('AC')} と {S('BD')} が点 {S('E')} で交わっています。"
          f"{S('AE')}＝4cm，{S('BE')}＝6cm，{S('DE')}＝2cm のとき，{S('CE')} の長さを求めなさい。</div></div>"
          f"<div class=fg>{f2.svg(ans, 74, 62)}</div>"
          f"<div class=wk>{st('問1と同じく ' + TRI('ABE') + '∽' + TRI('DCE'), S('AE') + '：' + S('DE') + '＝' + S('BE') + '：' + S('CE'), T(r'4:2=6:\mathrm{CE}'), T(r'4\,\mathrm{CE}=12'))}</div>"
          f"<div class=lns>{ln('3cm', 28, S('CE') + '＝')}</div></div>")
    q3 = (f"<div class=cell><div class=tx><span class=no>☆3</span><div>弧 {S('BD')}＝弧 {S('DC')}，{S('E')} は {S('AD')} と {S('BC')} の交点です（その3(2)と同じ）。"
          f"{S('AB')}＝6cm，{S('AC')}＝8cm，{S('AE')}＝4cm のとき，{S('AD')} の長さを求めなさい。</div></div>"
          f"<div class=fg>{f3.svg(ans, 74, 62)}</div>"
          f"<div class=wk>{st(TRI('ABD') + '∽' + TRI('AEC') + ' より', S('AB') + '：' + S('AE') + '＝' + S('AD') + '：' + S('AC'), T(r'6:4=\mathrm{AD}:8'), T(r'4\,\mathrm{AD}=48'))}</div>"
          f"<div class=lns>{ln('12cm', 28, S('AD') + '＝')}</div></div>")
    return wrap(ans, f"{head(4, '証明を書いて，使う', ans)}{q1}<div class=p4b>{q2}{q3}</div>")


def pages(ans):
    return page1(ans) + page2(ans) + page3(ans) + page4(ans)


def check():
    p1(), p2(), p3(), fig_p4_len(), fig_star()        # 図を作るときに長さ・角・相似を座標で確かめている
    print("確認OK：図の長さ・等しい角・相似の対応（座標で確認）")


if __name__ == "__main__":
    check()
    write_pdfs([(doc(CSS, pages(False)), f"{FILE}.pdf"), (doc(CSS, pages(True)), f"{FILE}_ans.pdf")])
