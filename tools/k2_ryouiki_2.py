"""高2 数学Ⅱ「不等式の表す領域」練習2（12/22 火・A4 4ページ）
k2_ryouiki_1（12/18）と同じ形・同じ並びで数を変えた別パターン。
その1 ＝ y＞mx＋n／y＜mx＋n（上側・下側）
その2 ＝ ax＋by＋c＞0 を y について解いてから（y の係数が負なら向きが逆）
その3 ＝ x＞a・y＜b など
その4 ＝ 円の内部・外部（☆ 中心が原点でない円）
紙面・図・答えは k2_ryouiki_1 の `page1`〜`page4` に問題のリストを渡して作る。
前のプリント（k2_ryouiki_1）と同じ式・同じ領域がないか assert で確かめる。
実行：cd tools && python3 k2_ryouiki_2.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import k2_ryouiki_1 as R  # noqa: E402

NAME = "k2_ryouiki_2"
Q = R.R

P1 = [R.line_item(1, -2, ">="), R.line_item(-3, 3, "<"), R.line_item(Q(-1, 2), 2, ">"),
      R.line_item(2, 1, "<="), R.line_item(-1, -3, ">"), R.line_item(Q(1, 3), 1, "<")]
P2 = [R.general_item(1, 1, 2, ">"), R.general_item(3, -1, 3, ">="), R.general_item(1, 3, -3, "<"),
      R.general_item(2, 1, -2, "<="), R.general_item(1, -1, -2, "<"), R.general_item(2, -3, 6, ">=")]
P3 = [R.simple_axis("x", "<", 3), R.axis_item(0, 3, -3, "<="), R.axis_item(-1, 0, 2, ">"),
      R.simple_axis("y", ">=", -2), R.axis_item(2, 0, 4, ">="), R.axis_item(0, -1, -1, "<")]
P4 = [R.circle_item(0, 0, 9, "<="), R.circle_item(0, 0, 4, ">"), R.circle_item(0, 0, 25, "<"),
      R.circle_item(0, 0, 1, ">="), R.circle_item(-1, 1, 9, "<"), R.circle_item(2, -1, 4, ">=")]

# 前のプリント（k2_ryouiki_1）と同じ式・同じ領域がないか
OLD = [R.line_item(1, 1, ">"), R.line_item(2, -3, "<"), R.line_item(-1, 2, ">="),
       R.line_item(3, 0, "<="), R.line_item(-2, 4, ">"), R.line_item(Q(1, 2), -1, "<="),
       R.general_item(1, 1, -3, "<"), R.general_item(2, -1, 4, ">"), R.general_item(1, 2, -4, ">="),
       R.general_item(3, -1, -3, "<="), R.general_item(2, 3, 6, "<"), R.general_item(1, -2, 2, ">"),
       R.simple_axis("x", ">", 2), R.simple_axis("x", "<=", -1), R.simple_axis("y", "<", 2),
       R.axis_item(0, 2, 6, ">="), R.axis_item(1, 0, -4, ">="), R.axis_item(3, 0, 6, "<"),
       R.circle_item(0, 0, 4, "<"), R.circle_item(0, 0, 9, ">="), R.circle_item(0, 0, 16, "<="),
       R.circle_item(0, 0, 1, ">"), R.circle_item(1, 2, 4, "<"), R.circle_item(-2, 0, 9, ">=")]
key = lambda it: (it["q"], it["ytex"] if "ytex" in it else it["q"])
old_q = {it["q"] for it in OLD} | {it.get("ytex", it["q"]) for it in OLD}
new = P1 + P2 + P3 + P4
for it in new:
    assert it["q"] not in old_q and it.get("ytex", it["q"]) not in old_q, it["q"]
# 練習2の中でも同じ領域がないか
ys = [it.get("ytex", it["q"]) for it in new]
assert len(ys) == len(set(ys)), ys


def make_html():
    R.TAG = "練習2 "
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{R.KATEX}/katex.min.css">
<script src="file://{R.KATEX}/katex.min.js"></script>
<script src="file://{R.KATEX}/contrib/auto-render.min.js"></script>
<style>{R.CSS}</style></head><body class="__MODE__">
{R.page1(P1)}{R.page2(P2)}{R.page3(P3)}{R.page4(P4)}
<script>
renderMathInElement(document.body, {{delimiters:[{{left:"$", right:"$", display:false}}], throwOnError:true}});
document.body.setAttribute("data-done","1");
</script>
</body></html>"""


if __name__ == "__main__":
    R.make_html = make_html
    R.render(NAME)
