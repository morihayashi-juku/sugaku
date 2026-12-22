"""高2 数学Ⅱ「不等式の表す領域」練習2（12/22 火・A4 2ページ）
k2_ryouiki_1（4ページ）と同じ形で数を変えた2ページ版。
その1 ＝ 直線を境界線とする領域（そのままの形3問＋y について解く3問）
その2 ＝ x＞a・y＜b の形3問＋円の内部・外部3問（☆ 中心が原点でない円）
部品は k2_ryouiki_1 の `line_item` `general_item` `simple_axis` `axis_item` `circle_item` `cell` `fig` を使う。
前のプリント（k2_ryouiki_1）と同じ問題がないか assert で確かめる。
実行：cd tools && python3 k2_ryouiki_2.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import k2_ryouiki_1 as R  # noqa: E402

NAME = "k2_ryouiki_2"
Q = R.R

P1_LINE = [R.line_item(1, -2, ">="), R.line_item(-3, 3, "<"), R.line_item(Q(-1, 2), 2, ">")]
P1_GEN = [R.general_item(1, 1, 2, ">"), R.general_item(3, -1, 3, ">="), R.general_item(1, 3, -3, "<")]
P2_AXIS = [R.simple_axis("x", "<", 3), R.axis_item(0, 3, -3, "<="), R.axis_item(-1, 0, 2, ">")]
P2_CIR = [R.circle_item(0, 0, 9, "<="), R.circle_item(0, 0, 4, ">"), R.circle_item(-1, 1, 9, "<")]

# 前のプリントと同じ問題がないか（問題の式で比べる）
OLD = {
    "1line": [R.line_item(1, 1, ">"), R.line_item(2, -3, "<"), R.line_item(-1, 2, ">="),
              R.line_item(3, 0, "<="), R.line_item(-2, 4, ">"), R.line_item(Q(1, 2), -1, "<=")],
    "1gen": [R.general_item(1, 1, -3, "<"), R.general_item(2, -1, 4, ">"), R.general_item(1, 2, -4, ">="),
             R.general_item(3, -1, -3, "<="), R.general_item(2, 3, 6, "<"), R.general_item(1, -2, 2, ">")],
    "axis": [R.simple_axis("x", ">", 2), R.simple_axis("x", "<=", -1), R.simple_axis("y", "<", 2),
             R.axis_item(0, 2, 6, ">="), R.axis_item(1, 0, -4, ">="), R.axis_item(3, 0, 6, "<")],
    "cir": [R.circle_item(0, 0, 4, "<"), R.circle_item(0, 0, 9, ">="), R.circle_item(0, 0, 16, "<="),
            R.circle_item(0, 0, 1, ">"), R.circle_item(1, 2, 4, "<"), R.circle_item(-2, 0, 9, ">=")],
}
old_q = {it["q"] for v in OLD.values() for it in v}
for it in P1_LINE + P1_GEN + P2_AXIS + P2_CIR:
    assert it["q"] not in old_q, it["q"]


def header(no, title):
    return f"""<div class="hd"><div class="ht"><span class="tag">数学Ⅱ 不等式の表す領域 練習2 その{no}</span>{title}<span class="key">解答</span></div>
<div class="nm">名前（　　　　　　　　）</div></div>"""


def page1():
    cells = [R.cell(i + 1, it, "line") for i, it in enumerate(P1_LINE)]
    cells += [R.cell(i + 4, it, "general") for i, it in enumerate(P1_GEN)]
    ex = R.line_item(1, 2, ">")
    return f"""<section class="page">
{header(1, "直線を境界線とする領域")}
<div class="box"><div class="bx"><div>
<b>ポイント</b>　① $y\\gt mx+n$ → 直線の<b>上側</b>、$y\\lt mx+n$ → <b>下側</b><br>
② $ax+by+c\\gt 0$ の形は、まず <b>$y$ について解く</b>。$y$ の係数が<b>マイナス</b>なら<b>不等号の向きが逆</b>。<br>
③ ＝があれば境界線を<b>含む（実線）</b>、なければ<b>含まない（点線）</b>。
</div><div class="mini">{R.fig(ex['spec'], always=True, size=28, label='y＞x＋2：上側・点線')}</div></div></div>
{R.GUIDE}
<h3><span class="sn">1</span>次の不等式の表す領域を図示せよ。(4)〜(6) は $y$ について解いてから。</h3>
{R.grid(cells)}
</section>"""


def page2():
    cells = [R.cell(i + 1, it, "axis") for i, it in enumerate(P2_AXIS)]
    cells += [R.cell(i + 4, it, "circle") for i, it in enumerate(P2_CIR)]
    cells[5] = cells[5].replace('<span class="no">(6)</span>', '<span class="no">(6)☆</span>')
    ex = R.circle_item(0, 0, 9, "<")
    return f"""<section class="page">
{header(2, "x＞a・y＜b と 円の内部・外部")}
<div class="box"><div class="bx"><div>
<b>ポイント</b>　① $x\\gt a$ → 直線 $x=a$ の<b>右側</b>、$x\\lt a$ → <b>左側</b>　／　$y\\gt b$ → 直線 $y=b$ の<b>上側</b>、$y\\lt b$ → <b>下側</b><br>
② $x^2+y^2\\lt r^2$ → 円の<b>内部</b>、$x^2+y^2\\gt r^2$ → 円の<b>外部</b>（中心 O、半径 $r$）<br>
③ ＝があれば境界線を<b>含む（実線）</b>、なければ<b>含まない（点線）</b>。
</div><div class="mini">{R.fig(ex['spec'], always=True, size=28, label='x²＋y²＜9：内部・点線')}</div></div></div>
{R.GUIDE}
<h3><span class="sn">2</span>次の不等式の表す領域を図示せよ。</h3>
{R.grid(cells)}
</section>"""


def make_html():
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{R.KATEX}/katex.min.css">
<script src="file://{R.KATEX}/katex.min.js"></script>
<script src="file://{R.KATEX}/contrib/auto-render.min.js"></script>
<style>{R.CSS}</style></head><body class="__MODE__">
{page1()}{page2()}
<script>
renderMathInElement(document.body, {{delimiters:[{{left:"$", right:"$", display:false}}], throwOnError:true}});
document.body.setAttribute("data-done","1");
</script>
</body></html>"""


if __name__ == "__main__":
    R.make_html = make_html
    R.render(NAME)
