"""中2 実力テスト対策④ 合同の証明（木12/17）4ページ＋こたえ4ページ（赤で書きこみ）

  cd tools && python3 c2_jitsu_goudou1.py

  実力テスト（2年・1月）の大問4「三角形の合同の証明を記述」に向けて、過去の2年・1月（令和元〜5年度）に出た形を、
  穴うめ → 証明を書く の順に1ページ1テーマで。
  ① 中点と対頂角・平行線の錯角（穴うめ2問）            … 令和元年度の形
  ② 正方形と合同（穴うめ＋角度）                        … 令和2・5年度の形
  ③ 正三角形が2つ（証明を書く＋角度）                   … 令和3年度の形
  ④ 直角二等辺三角形と垂線（証明を書く＋長さ・面積）    … 令和4年度の形
- 証明の解答欄は罫線なしの枠だけ（先生の希望 11/11）。
- 図は実際の角度・長さで描き、図から測りなおして問題の数字と合っているか確かめる（Fig.angle の value・assert）。
- 出力：pdf/c2_jitsu_goudou1.pdf と c2_jitsu_goudou1_ans.pdf
"""
import math

from texlib import doc, tex as T, write_pdfs
from c2_teiki_2kimatsu import Fig, u, add, ang
from c2_kakuritsu_nyumon import point
from c2_nitouhen1 import ticks, labels
from c2_chokkaku1 import CSS as CCSS, right_mark, foot

FILE = "c2_jitsu_goudou1"
ANS = False


def b(w, v=""):
    if ANS:
        return f"<span class='ul fill' style='width:{w}mm'>{v}</span>"
    return f"<span class=ul style='width:{w}mm'></span>"


def head(n, title):
    right = ("<span class=kotae>こたえ</span>" if ANS else
             "<span class=cl>（　）組（　）番　名前 <span class=u style='width:34mm'></span></span>")
    return (f"<div class=head><b>中2数学 実力テスト対策④ 合同の証明</b>"
            f"<span class=sub>{'①②③④'[n - 1]} {title}</span>{right}</div>")


def big(label, text):
    return f"<div class=big><span class=box>{label}</span>{text}</div>"


def frm(html, cls="frm"):
    return f"<div class={cls}>{html if ANS else ''}</div>"


def close(p, q, eps=1e-6):
    return abs(p - q) < eps


# ---------- ① 中点と対頂角・平行線の錯角 ----------
def fig1a():
    Fg = Fig(52, 40)
    O = (26, 20)
    A, B = add(O, u(145), 18), add(O, u(-35), 18)
    C, D = add(O, u(205), 14), add(O, u(25), 14)
    Fg.line(A, B); Fg.line(C, D); Fg.line(A, C); Fg.line(D, B)
    ticks(Fg, A, O); ticks(Fg, O, B); ticks(Fg, C, O, 2); ticks(Fg, O, D, 2)
    labels(Fg, [("A", A, -1.2, 0, "end"), ("B", B, 1.2, 2.6, "start"), ("C", C, -1.4, 2.4, "end"),
                ("D", D, 1.4, 0, "start"), ("O", O, 0, 5, "middle")])
    assert close(math.dist(A, O), math.dist(B, O)) and close(math.dist(C, O), math.dist(D, O))
    return Fg.svg()


def fig1b():
    Fg = Fig(56, 38)
    A, B = (4, 33), (36, 33)
    C, D = (18, 6), (50, 6)
    O = ((A[0] + D[0]) / 2, (A[1] + D[1]) / 2)
    assert close(O[0], (B[0] + C[0]) / 2) and close(O[1], (B[1] + C[1]) / 2)   # AD と BC は O で交わる
    Fg.line(A, B); Fg.line(C, D); Fg.line(A, D); Fg.line(B, C)
    Fg.par((20, 33)); Fg.par((34, 6))
    labels(Fg, [("A", A, -1.2, 0, "end"), ("B", B, 1.2, 0, "start"), ("C", C, -1.2, 2.6, "end"),
                ("D", D, 1.2, 2.6, "start"), ("O", O, 0, 5, "middle")])
    return Fg.svg()


def page1():
    pt = point("<b>証明の型</b>　① どの三角形とどの三角形か　② 等しい辺・角を、<b>理由（根拠）</b>をつけて3つ　"
               "③ 合同条件　④ 合同から言えること。<br>"
               "<b>理由に使う言葉</b>：仮定から／〇〇は共通／対頂角は等しいから／平行線の錯角（同位角）は等しいから／"
               "正方形・正三角形の辺（角）だから。<br>"
               "<b>合同条件</b>：3組の辺／2組の辺とその間の角／1組の辺とその両端の角　がそれぞれ等しい。")
    p1 = ("（証明）△AOCと△BODにおいて<br>"
          f"仮定から　AO＝{b(14, 'BO')}　…①<br>"
          f"仮定から　CO＝{b(14, 'DO')}　…②<br>"
          f"{b(26, '対頂角')} は等しいから　∠AOC＝∠{b(14, 'BOD')}　…③<br>"
          f"①、②、③より、{b(72, '2組の辺とその間の角')} がそれぞれ等しいから　△AOC≡△{b(14, 'BOD')}<br>"
          f"合同な図形の対応する {b(12, '角')} は等しいから　∠OAC＝∠{b(14, 'OBD')}<br>"
          f"{b(14, '錯角')} が等しいから　AC∥DB")
    p2 = ("（証明）△ABOと△DCOにおいて<br>"
          f"仮定から　AB＝{b(14, 'DC')}　…①<br>"
          f"AB∥CDより、平行線の {b(14, '錯角')} は等しいから　∠BAO＝∠{b(14, 'CDO')}　…②<br>同じように、平行線の錯角は等しいから　∠ABO＝∠{b(14, 'DCO')}　…③<br>"
          f"①、②、③より、{b(72, '1組の辺とその両端の角')} がそれぞれ等しいから　△ABO≡△{b(14, 'DCO')}<br>"
          f"合同な図形の対応する辺は等しいから　AO＝{b(14, 'DO')}")
    return (f"<div class=page>{head(1, '中点・対頂角・平行線（穴うめ）')}{pt}"
            f"{big('1', '線分ABとCDが点Oで交わり、AO＝BO、CO＝DO です。△AOC≡△BOD を証明し、それを使って AC∥DB を示します。空らんをうめなさい。')}"
            f"<div class=row><div class='lft blk'><div class=proof>{p1}</div></div><div class=rgt>{fig1a()}</div></div>"
            f"{big('2', 'AB∥CD、AB＝CD で、線分ADとBCが点Oで交わっています。点OがADの中点であることを証明します。空らんをうめなさい。')}"
            f"<div class=row><div class='lft blk'><div class=proof>{p2}</div></div><div class=rgt>{fig1b()}</div></div></div>")


# ---------- ② 正方形と合同 ----------
SQ = 40
TH2 = 20            # ∠BAE


def sq_pts():
    B = (6, 5)
    C, D_, A = (B[0] + SQ, B[1]), (B[0] + SQ, B[1] + SQ), (B[0], B[1] + SQ)
    be = SQ * math.tan(math.radians(TH2))
    E = (B[0] + be, B[1])
    F = (C[0], C[1] + be)                      # CF＝BE
    return A, B, C, D_, E, F


def inter_seg(P1, P2, Q1, Q2):
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = P1, P2, Q1, Q2
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


def fig2():
    Fg = Fig(54, 52)
    A, B, C, D_, E, F = sq_pts()
    G = inter_seg(A, E, B, F)
    Fg.poly([A, B, C, D_]); Fg.line(A, E); Fg.line(B, F)
    ticks(Fg, B, E); ticks(Fg, C, F)
    Fg.angle(A, B, E, f"{TH2}°", 9, 3.4, TH2)
    labels(Fg, [("A", A, -1.2, 0, "end"), ("B", B, -1.2, 2.6, "end"), ("C", C, 1.2, 2.6, "start"),
                ("D", D_, 1.2, 0, "start"), ("E", E, 0, 5, "middle"), ("F", F, 1.4, 1.2, "start"),
                ("G", G, -1.6, -1.4, "end")])
    # 答えの確かめ：∠BFC＝70°、∠AGB＝90°
    assert close(ang(F, B, C), 90 - TH2) and close(ang(G, A, B), 90)
    assert close(math.dist(B, E), math.dist(C, F))
    return Fg.svg()


def page2():
    pt = point("正方形では<b>4つの辺が等しく、4つの角はどれも90°</b>。「正方形の辺だから AB＝BC」「正方形の角だから ∠ABE＝∠BCF＝90°」のように理由を書く。<br>"
               "合同がわかったら、<b>対応する角が等しい</b>ことを使って、角度や垂直を考える。")
    p = ("（証明）△ABEと△BCFにおいて<br>"
         f"{b(30, '正方形の辺')} だから　AB＝{b(14, 'BC')}　…①<br>"
         f"仮定から　BE＝{b(14, 'CF')}　…②<br>"
         f"{b(30, '正方形の角')} だから　∠ABE＝∠{b(14, 'BCF')}＝90°　…③<br>"
         f"①、②、③より、{b(72, '2組の辺とその間の角')} がそれぞれ等しいから<br>"
         f"△ABE≡△{b(14, 'BCF')}")
    qs = (f"<div class=pt>(2)　∠BAE＝{TH2}° のとき、∠BFC の大きさを求めなさい。</div>"
          + frm(f"合同だから ∠CBF＝∠BAE＝{TH2}°。△BCFで {T('\\angle BFC=180^\\circ-90^\\circ-20^\\circ=70^\\circ')}", "frm2")
          + f"<div class=ans style='align-self:flex-end'>答　∠BFC＝{b(16, '70')}°</div>"
          f"<div class=pt>(3)　AEとBFの交点をGとします。∠AGB の大きさを求めなさい。</div>"
          + frm(f"{T('\\angle ABG=90^\\circ-20^\\circ=70^\\circ')}（∠CBF＝20°だから）。△ABGで "
                f"{T('\\angle AGB=180^\\circ-20^\\circ-70^\\circ=90^\\circ')}。"
                "（∠BAEの大きさが何度でも、∠ABG＋∠BAG＝90° なので、いつも AE⊥BF になる）", "frm2")
          + f"<div class=ans style='align-self:flex-end'>答　∠AGB＝{b(16, '90')}°</div>")
    return (f"<div class=page>{head(2, '正方形と合同（穴うめ＋角度）')}{pt}"
            f"{big('1', '正方形ABCDの辺BC上に点E、辺CD上に点Fを、BE＝CF となるようにとります。')}"
            f"<div class=row style='flex:none'><div class='lft blk'><div class=pt>(1)　△ABE≡△BCF を証明します。空らんをうめなさい。</div>"
            f"<div class=proof>{p}</div></div><div class=rgt>{fig2()}</div></div>"
            f"<div class=qs2>{qs}</div></div>")


# ---------- ③ 正三角形が2つ ----------
TH3 = 25            # ∠CAE


def tri3():
    B = (5, 6)
    s2 = 28 * math.sin(math.radians(TH3)) / math.sin(math.radians(180 - 120 - TH3))   # ∠CAE＝TH3 になる CE
    C = (B[0] + 28, B[1])
    E = (C[0] + s2, B[1])
    A = add(B, u(60), 28)
    D_ = add(C, u(60), s2)
    return A, B, C, D_, E


def fig3():
    Fg = Fig(58, 38)
    A, B, C, D_, E = tri3()
    P = inter_seg(A, E, B, D_)
    Fg.line(B, E); Fg.line(A, B); Fg.line(A, C); Fg.line(D_, C); Fg.line(D_, E)
    Fg.line(A, E, .4); Fg.line(B, D_, .4)
    for X_, Y_, Z_ in ((A, B, C), (D_, C, E)):
        for P1, P2 in ((X_, Y_), (Y_, Z_), (Z_, X_)):
            assert close(math.dist(P1, P2), math.dist(X_, Y_))
    labels(Fg, [("A", A, 0, -1.6, "middle"), ("B", B, -1.2, 2.6, "end"), ("C", C, 0, 5, "middle"),
                ("D", D_, 0, -1.6, "middle"), ("E", E, 1.2, 2.6, "start"), ("P", P, 0, -2.2, "middle")])
    return Fg.svg(), (A, B, C, D_, E, P)


def page3():
    pt = point("<b>正三角形</b>では3つの辺が等しく、3つの角はどれも60°。<br>"
               "等しい角が「60°＋共通の角」になっているときは、<b>∠ACE＝∠ACD＋60°、∠BCD＝∠ACD＋60°</b> のように、"
               "たし算で等しいことを示す。")
    svg, (A, B, C, D_, E, P) = fig3()
    # 確かめ：△ACE≡△BCD（2辺と間の角）、∠APB＝60°
    assert close(math.dist(A, E), math.dist(B, D_))
    assert close(ang(C, A, E), ang(C, B, D_)) and close(ang(C, A, E), 120)
    assert close(ang(P, A, B), 60) and close(ang(A, C, E), TH3) and close(ang(B, C, D_), TH3)
    a1 = ("（証明）△ACEと△BCDにおいて<br>"
          "△ABCは正三角形だから　AC＝BC　…①<br>"
          "△DCEは正三角形だから　CE＝CD　…②<br>"
          "∠ACE＝∠ACD＋∠DCE＝∠ACD＋60°<br>"
          "∠BCD＝∠BCA＋∠ACD＝60°＋∠ACD　よって　∠ACE＝∠BCD　…③<br>"
          "①、②、③より、2組の辺とその間の角がそれぞれ等しいから　△ACE≡△BCD")
    qs = (f"<div class=pt>(2)　∠CAE＝{TH3}° のとき、∠CBD の大きさを求めなさい。</div>"
          + frm("(1)より △ACE≡△BCD。対応する角は等しいから　∠CBD＝∠CAE＝25°", "frm2 sm")
          + f"<div class=ans style='align-self:flex-end'>答　∠CBD＝{b(16, '25')}°</div>"
          f"<div class=pt>(3)☆　AEとBDの交点をPとします。∠APB の大きさを求めなさい。</div>"
          + frm("図の角を1つずつ書きこむ。<br>"
                "∠BAP＝∠BAC＋∠CAE＝60°＋25°＝85°、　∠ABP＝∠ABC－∠CBD＝60°－25°＝35°<br>"
                f"△ABPで　{T('\\angle APB=180^\\circ-85^\\circ-35^\\circ=60^\\circ')}", "frm2 sm")
          + f"<div class=ans style='align-self:flex-end'>答　∠APB＝{b(16, '60')}°</div>")
    return (f"<div class=page>{head(3, '正三角形が2つ（証明を書く）')}{pt}"
            f"{big('1', '3点B、C、Eはこの順に一直線上にあり、△ABCと△DCEは、直線BEの同じ側にある正三角形です。')}"
            f"<div class=row style='flex:none;height:92mm'><div class=lft><div class=pt>(1)　△ACE≡△BCD を証明しなさい。</div>"
            f"<div class=frm>{a1 if ANS else ''}</div></div><div class=rgt>{svg}</div></div>"
            f"<div class=qs2>{qs}</div></div>")


# ---------- ④ 直角二等辺三角形と垂線 ----------
BD4, CE4, K4 = 3, 5, 5.2        # BD＝3cm、CE＝5cm、1cm を 5.2mm で描く


def tri4():
    th = math.degrees(math.atan2(BD4, CE4))          # AB と ℓ のつくる角
    Lm = math.hypot(BD4, CE4) * K4
    A = (4 + CE4 * K4, 6)
    B = add(A, u(180 - th), Lm)
    Cc = add(A, u(90 - th), Lm)
    D_, E = foot(B, A, (A[0] + 1, A[1])), foot(Cc, A, (A[0] + 1, A[1]))
    return A, B, Cc, D_, E


def fig4():
    Fg = Fig(52, 42)
    A, B, Cc, D_, E = tri4()
    Fg.line((1, A[1]), (51, A[1])); Fg.poly([A, B, Cc]); Fg.line(B, D_); Fg.line(Cc, E)
    right_mark(Fg, A, B, Cc); right_mark(Fg, D_, B, A); right_mark(Fg, E, Cc, (E[0] + 5, E[1]))
    ticks(Fg, A, B); ticks(Fg, A, Cc)
    Fg.text((51, A[1]), "ℓ", 0, -1.2, "end", 4.4, True)
    labels(Fg, [("A", A, 0, 5, "middle"), ("B", B, -1.2, 0, "end"), ("C", Cc, 0, -1.6, "middle"),
                ("D", D_, 0, 5, "middle"), ("E", E, 0, 5, "middle")])
    # 確かめ：BD＝3、CE＝5、DA＝5、AE＝3（cm）
    assert close(math.dist(B, D_) / K4, BD4) and close(math.dist(Cc, E) / K4, CE4)
    assert close(math.dist(D_, A) / K4, CE4) and close(math.dist(A, E) / K4, BD4)
    assert close(ang(A, B, Cc), 90) and close(math.dist(A, B), math.dist(A, Cc))
    return Fg.svg()


def page4():
    pt = point("<b>直角三角形の合同条件</b>：斜辺と1つの鋭角／斜辺と他の1辺 がそれぞれ等しい（「直角三角形の」と書く）。<br>"
               "一直線上の角は180°。直角が2つ並ぶ図では「<b>∠DBA＝90°－∠DAB、∠EAC＝180°－90°－∠DAB</b>」のように、"
               "同じ角から引いて等しい角を見つける。")
    a1 = ("（証明）△DBAと△EACにおいて<br>"
          "仮定から　∠BDA＝∠AEC＝90°　…①　　　仮定から　AB＝CA　…②<br>"
          "△DBAで　∠DBA＝180°－90°－∠DAB＝90°－∠DAB<br>"
          "一直線だから　∠EAC＝180°－90°－∠DAB＝90°－∠DAB　よって　∠DBA＝∠EAC　…③<br>"
          "①、②、③より、直角三角形の斜辺と1つの鋭角がそれぞれ等しいから　△DBA≡△EAC")
    area = (BD4 + CE4) * (BD4 + CE4) / 2
    assert area == 32
    qs = (f"<div class=pt>(2)　BD＝{BD4}cm、CE＝{CE4}cm のとき、DE の長さを求めなさい。</div>"
          + frm(f"合同だから DA＝EC＝{CE4}cm、AE＝BD＝{BD4}cm。　DE＝DA＋AE＝{CE4}＋{BD4}＝{BD4 + CE4}（cm）", "frm2 sm")
          + f"<div class=ans style='align-self:flex-end'>答　{b(16, str(BD4 + CE4))}cm</div>"
          f"<div class=pt>(3)☆　(2)のとき、四角形DBCE の面積を求めなさい。</div>"
          + frm(f"BD∥CE（どちらも ℓ に垂直）なので、四角形DBCEは台形。高さは DE＝8cm。<br>"
                f"{T('(3+5)\\times 8\\div 2=32')}（cm²）", "frm2 sm")
          + f"<div class=ans style='align-self:flex-end'>答　{b(16, '32')}cm²</div>")
    return (f"<div class=page>{head(4, '直角二等辺三角形と垂線（証明を書く）')}{pt}"
            f"{big('1', '∠BAC＝90°、AB＝AC の直角二等辺三角形ABCの頂点Aを通る直線ℓに、頂点B、Cから垂線BD、CEをひきます。')}"
            f"<div class=row style='flex:none;height:88mm'><div class=lft><div class=pt>(1)　△DBA≡△EAC を証明しなさい。</div>"
            f"<div class=frm>{a1 if ANS else ''}</div></div><div class=rgt>{fig4()}</div></div>"
            f"<div class=qs2>{qs}</div></div>")


CSS = CCSS + """
.row .rgt { align-self: center; }
.lft.blk { display: block; }
.lft.blk .proof { display: block; }
.frm2.sm { flex: 1; font-size: 9.5pt; line-height: 1.8; }
"""


def build(ans):
    global ANS
    ANS = ans
    return page1() + page2() + page3() + page4()


if __name__ == "__main__":
    build(False)
    print("確認OK：図の角度・長さと問題の数字")
    write_pdfs([
        (doc(CSS, build(False)), f"{FILE}.pdf"),
        (doc(CSS, build(True)), f"{FILE}_ans.pdf"),
    ])
