"""中2 実力テスト（2年・1月）の PDF を作る共通部品。c3_jitsu_* の部品（Q・A・W・BX・lines・build・T・L…）をそのまま使う。"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from c3_jitsu_test import A, W, BX, Q, lines, OUT  # noqa: E402,F401
from c3_jitsu2_test import build, _arc  # noqa: E402,F401
from c3_jitsu3_test import T, L, right_mark  # noqa: E402,F401


def make_header(tag):
    def header(title, page=None):
        p = f"（{page}）" if page else ""
        return (f'<div class="hd"><div class="ht"><span class="tag">{tag}</span>{title}{p}<span class="key">解答</span></div>'
                '<div class="nm">　月　　日　名前（　　　　　　　　　）</div></div>')
    return header


def svg(w, h, s, x0=0, y0=0):
    return f'<svg width="{w:.0f}" height="{h:.0f}" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}">{s}</svg>'


def dot(p, r=2.3, col="#000"):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{col}"/>'


def circle(c, r, col="#000", w=1, dash=False):
    d = ' stroke-dasharray="3 3"' if dash else ""
    return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r:.1f}" fill="none" stroke="{col}" stroke-width="{w}"{d}/>'


def poly(pts, w=1.2, fill="none", col="#000"):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{col}" stroke-width="{w}"/>'


def ang(c, p):
    """点 c から見た p の向き（度・画面で上が正）"""
    return math.degrees(math.atan2(-(p[1] - c[1]), p[0] - c[0]))


def arc_at(c, r, p, w=10):
    """中心 c・半径 r の円の、p の向きの前後 w 度だけの小さな弧（作図の跡）"""
    a = ang(c, p)
    return _arc(c, r, a + w, a - w)


def circ_x(c1, r1, c2, r2, up=True):
    """2円の交点（画面で上側＝y が小さいほう、up=False なら下側）"""
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0))
    mx, my = c1[0] + a * dx / d, c1[1] + a * dy / d
    p1 = (mx + h * dy / d, my - h * dx / d)
    p2 = (mx - h * dy / d, my + h * dx / d)
    hi, lo = (p1, p2) if p1[1] < p2[1] else (p2, p1)
    return hi if up else lo


def perp_bis(p, q, r=None, ext=1.6, col="#000"):
    """線分 pq の垂直二等分線の作図（両端の弧2組＋直線）。こたえ用（.cons の中で使う）"""
    r = r or math.dist(p, q) * 0.75
    u, v = circ_x(p, r, q, r, True), circ_x(p, r, q, r, False)
    s = arc_at(p, r, u, 9) + arc_at(q, r, u, 9) + arc_at(p, r, v, 9) + arc_at(q, r, v, 9)
    m = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
    d = (u[0] - m[0], u[1] - m[1])
    s += L((m[0] + d[0] * ext, m[1] + d[1] * ext), (m[0] - d[0] * ext, m[1] - d[1] * ext), 1.1, False, col)
    return s, u, v


def run(JOBS):
    from playwright.sync_api import sync_playwright
    only = sys.argv[1:]
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for name, fn in JOBS:
            if only and name not in only:
                continue
            body = fn()
            for mode, suffix in [("mondai", ""), ("kaitou", "_ans")]:
                hp = pathlib.Path(f"/tmp/{name}_{mode}.html")
                hp.write_text(build(body, mode), encoding="utf-8")
                pg = br.new_page(viewport={"width": 794, "height": 1123})
                pg.goto(f"file://{hp}")
                pg.wait_for_selector("body[data-done]")
                pg.evaluate("document.fonts.ready")
                bad = pg.evaluate("""() => { const r = []; document.querySelectorAll('.page').forEach((p, i) => {
                    if (p.scrollHeight > p.clientHeight + 1) r.push('ページ' + (i + 1) + ' はみ出し ' + (p.scrollHeight - p.clientHeight) + 'px'); }); return r; }""")
                if bad:
                    print("!!", name + suffix, bad)
                pg.pdf(path=str(OUT / f"{name}{suffix}.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
                pg.close()
        br.close()
