"""高2 数学Ⅱ「不等式の表す領域」練習3（12/25 金・A4 2ページ・境界線は一次関数の直線だけ）
先生の希望「領域のグラフをかく練習・一次関数で」。円や x＝a・y＝b は入れない。
その1 ＝ y＞mx＋n／y＜mx＋n、その2 ＝ ax＋by＋c＞0 を y について解いてから（後半3問は y の係数が負）
k2_ryouiki_1 の page1・page2 を使い、答えのらんは「通る点2つ → 実線・点線 → 上側・下側」とかく順にした（cell を差しかえ）。
練習1・2と同じ直線がないか assert で確かめる。
実行：cd tools && python3 k2_ryouiki_3.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import k2_ryouiki_1 as R  # noqa: E402
import k2_ryouiki_2 as R2  # noqa: E402

NAME = "k2_ryouiki_3"
Q = R.R

P1 = [R.line_item(1, 3, "<"), R.line_item(2, -1, ">="), R.line_item(-1, 4, "<="),
      R.line_item(-2, -1, ">"), R.line_item(Q(1, 2), 2, ">="), R.line_item(Q(-2, 3), 1, "<")]
P2 = [R.general_item(3, 1, -2, "<="), R.general_item(2, 1, 3, ">"), R.general_item(1, 2, 2, "<"),
      R.general_item(1, -1, -4, ">="), R.general_item(2, -3, -3, ">"), R.general_item(3, -2, 2, "<=")]


def pick(it):
    """2点め：軸の上の点か、目もりの内側でとりやすい点（y の絶対値が小さいもの）"""
    m, n = mn(it)
    c = [(x, int(m * x + n)) for x in range(-4, 5) if abs(x) >= 2 and (m * x + n).is_integer and abs(m * x + n) <= R.LIM]
    it["pts"] = it["spec"]["pts"] = [(0, int(n)), min(c, key=lambda p: (abs(p[1]), -p[0]))]


def mn(it):
    return it["spec"]["m"], it["spec"]["n"]


old = {mn(it) for it in R2.OLD + R2.new if it["spec"]["kind"] == "line"}
new = [mn(it) for it in P1 + P2]
assert not old & set(new) and len(new) == len(set(new)), new
for it in P1 + P2:
    pick(it)
    m, n = mn(it)
    assert len(it["pts"]) == 2 and all(y == m * x + n for x, y in it["pts"])


def cell(no, it, kind):
    p = [R.ans(R.M(f"({x},\\,{y})"), 15) for x, y in it["pts"]]
    first = f"{R.ans(R.M(it['ytex']), 30)}<br>" if kind == "general" else ""
    w = "<br>".join(R.M(s) for s in it["steps"][:-1]) if kind == "general" else ""
    line = "点線" if it["spec"]["strict"] else "実線"
    return f"""<div class="it"><div class="q"><span class="no">({no})</span>{R.M(it['q'])}</div>
<div class="row">{R.fig(it['spec'], answer=True)}<div class="side"><div class="work">{w}</div><div class="a">{first}通る点 {p[0]}<br>　　　 {p[1]}<br>境界線は {R.ans(line, 14)}<br>直線の {R.ans(it['side'], 14)}</div></div></div></div>"""


def make_html():
    R.TAG = "練習3 "
    R.cell = cell
    R.GUIDE = ('<div class="guide">① 通る点を2つとる → ② 境界線をかく（＝があれば<b>実線</b>、なければ<b>点線</b>）'
               ' → ③ 上側か下側を斜線でぬる。</div>')
    p1 = re.sub(r'<br>\s*<span class="note">かき方：.*?</span>', "", R.page1(P1))  # かき方は GUIDE に書く
    assert "かき方：" not in p1
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{R.KATEX}/katex.min.css">
<script src="file://{R.KATEX}/katex.min.js"></script>
<script src="file://{R.KATEX}/contrib/auto-render.min.js"></script>
<style>{R.CSS}</style></head><body class="__MODE__">
{p1}{R.page2(P2)}
<script>
renderMathInElement(document.body, {{delimiters:[{{left:"$", right:"$", display:false}}], throwOnError:true}});
document.body.setAttribute("data-done","1");
</script>
</body></html>"""


if __name__ == "__main__":
    R.make_html = make_html
    R.render(NAME)
