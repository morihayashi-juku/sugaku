"""福高過去問：令和8年度 2学期中間考査（9/30 前段・10/1 後段）。 cd tools && python3 k1_fukkou_r8_09.py"""
from sympy import symbols, expand, solve, sqrt, Rational as R, S, Interval, Union
from sympy.solvers.inequalities import solve_univariate_inequality as ineq
from k1_fukkou_lib import build
from k1_fukkou_r7_10 import graph
x,a,b,c,k=symbols('x a b c k',real=True)
for l,r in [((x-4)**2-16,x*x-8*x),((x+3)**2-8,x*x+6*x+1),(2*(x-1)**2+5,2*x*x-4*x+7),(-(x-5)**2+4,-x*x+10*x-21),(2*(x-2)**2+1,2*x*x-8*x+9),((x-3)**2-1,x*x-6*x+8),((x+1)**2+2,x*x+2*x+3)]: assert expand(l-r)==0
assert set(solve(3*x*x-x-4))=={-1,R(4,3)} and set(solve(-2*x*x-3*x+5))=={1,R(-5,2)} and set(solve(2*x*x-6*x+3))=={(3-sqrt(3))/2,(3+sqrt(3))/2}
I=lambda e:ineq(e,x,relational=False)
assert I(x*x+4*x-5<0)==Interval.open(-5,1) and I(3*x*x-11*x+6>=0)==Union(Interval(-S.Infinity,R(2,3),True,False),Interval(3,S.Infinity,False,True))
assert I(-x*x-x+2<0)==Union(Interval.open(-S.Infinity,-2),Interval.open(1,S.Infinity)) and I(x*x-8*x+16<0)==S.EmptySet
assert I(x*x+3*x+1<=0)==Interval((-3-sqrt(5))/2,(-3+sqrt(5))/2) and I(x*x+2*x+4>0)==S.Reals
assert solve([a+b+c-3,c+2,a-b+c+3])=={a:2,b:3,c:-2}

def zen(s):
    q,sub,big,fr,tb,bl=s.q,s.sub,s.big,s.free,s.table,s.blank
    L1=(big(1,'以下の問いに答えよ。答のみを下の＜解答欄＞に記述せよ。必要があれば＜計算欄＞を用いてもよい。','知・技')
      +sub('(1)&ensp;縦の長さが $x$ cm，横の長さが縦よりも2cm長い長方形の面積を $y$ cm² とする。$y$ を $x$ の式で表せ。')
      +sub(r'(2)&ensp;$f(x)=2x+5$ について，次の値を求めよ。<br>　ⅰ）$f(2)$　　ⅱ）$f(-4)$　　ⅲ）$f\left(\dfrac{1}{2}\right)$')
      +sub('(3)&ensp;座標平面上で，次の点は第何象限にあるか。<br>　ⅰ）$A(-4,\\ 8)$　　ⅱ）$B(6,\\ -1)$　　ⅲ）$C(-5,\\ -3)$')
      +sub('(4)&ensp;次の式を平方完成せよ。（$y=a(x-p)^2+q$ の形で表せ。）<br>　ⅰ）$y=x^2-8x$　　ⅱ）$y=x^2+6x+1$<br>　ⅲ）$y=2x^2-4x+7$　　ⅳ）$y=-x^2+10x-21$')
      +'<div>＜計算欄＞</div><div style="flex:1"></div><div>＜解答欄＞</div>'
      +tb([("(1)",[("式","$y=x(x+2)$")]),("(2)",[("ⅰ)","$9$"),("ⅱ)","$-3$"),("ⅲ)","$6$")]),("(3)",[("ⅰ)","第2象限"),("ⅱ)","第4象限"),("ⅲ)","第3象限")]),
           ("(4)",[("ⅰ)","$y=(x-4)^2-16$")]),("(4)",[("ⅱ)","$y=(x+3)^2-8$")]),("(4)",[("ⅲ)","$y=2(x-1)^2+5$")]),("(4)",[("ⅳ)","$y=-(x-5)^2+4$")])]))
    n=lambda i:f'<span style="display:inline-block;border:1pt solid #000;padding:0 3mm;margin:0 .5mm">({i})</span>'
    ch=["$ax+b$","$ax^2+bx+c$","$x$軸","$y$軸","軸","頂点","原点","$a(x-p)^2+q$","2次","1次","下に凸","上に凸","円","直線","放物線"]
    choices='<div style="border:1pt dashed #000;padding:1mm 4mm;margin:1mm 0">＜選択肢＞<div style="display:grid;grid-template-columns:repeat(3,1fr)">'+''.join(f'<span>{"①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮"[i]} {c_}</span>' for i,c_ in enumerate(ch))+'</div></div>'
    box=lambda x_,y_,t:f'<rect x="{x_}" y="{y_}" width="40" height="20" fill="#fff" stroke="#000"/><text x="{x_+20}" y="{y_+15}" font-size="13" text-anchor="middle">{t}</text>'
    fig=('<svg width="230" height="150" style="align-self:center;flex:none"><path d="M40,35 Q115,205 190,35" fill="none" stroke="#000" stroke-width="1.5"/><path d="M115,28V128" stroke="#000" stroke-dasharray="3 3"/><circle cx="115" cy="120" r="3.5"/>'
         +box(52,3,"(4)")+'<path d="M92,18L111,38" stroke="#000"/>'+box(45,125,"(5)")+'<path d="M85,132L110,122" stroke="#000"/><text x="185" y="140" font-size="12" text-anchor="middle">【図（a＞0のとき）】</text></svg>')
    R1=(big(2,'下の空欄に最も当てはまる言葉や数式を，下の＜選択肢＞から選んで番号で＜解答欄＞に答えよ。【図】を参考にしてよい。','知・技')
      +f'<div style="line-height:2">関数 $y=2x^2-16x+33$ のように，$y$ が $x$ の{n(1)}式で表されるとき，$y$ は $x$ の2次関数であるという。<br>一般に，2次関数は $y=${n(2)}の形に表される。（ただし，$a\\neq 0$）<br>また，2次関数のグラフは{n(3)}となる。{n(3)}の対称軸を{n(4)}，{n(4)}と{n(3)}のグラフの交点を{n(5)}という。<br>特に，{n(2)}の式において，$a\\gt 0$ のときの形を{n(6)}，$a\\lt 0$ のときの形を{n(7)}であるという。<br>また，2次関数には，式そのものから{n(4)}と{n(5)}が読み取れ，グラフが描ける式 $y=${n(8)}の形の表し方もある。</div>'
      +fig+choices+tb([("",[("(1)","⑨"),("(2)","②"),("(3)","⑮"),("(4)","⑤")]),("",[("(5)","⑥"),("(6)","⑪"),("(7)","⑫"),("(8)","⑧")])])
      +'<p style="margin-left:0">以下の問いについては必要に応じて途中式等を記述せよ。評価に入る。</p>')
    def gq(num,eq,f,v,ax,pts,lines=()):
        t=lambda h,val:f'<tr><td style="width:14mm">{h}</td><td style="width:30mm">{s.red(val)}</td></tr>'
        calc='<div class="red">'+''.join(f'<div>{l}</div>' for l in lines)+'</div>' if s.ans else ''
        return (sub(f'({num})&ensp;${eq}$')+'<div class="free" style="display:flex;justify-content:space-between;align-items:center">'
          +f'<div>{calc}<table class="ans" style="width:auto">{t("頂点",f"$({v[0]},\\ {v[1]})$")}{t("軸",f"$x={ax}$")}</table></div><div style="border:1pt solid #000">'+graph(s,f,v[0],v[1],pts,170,150)+'</div></div>')
    h3='次の2次関数の頂点の座標と軸を答え，右の座標軸にグラフを描け。'
    R1+=big(3,h3,'思・判・表')+gq(1,"y=2x^2",lambda t:2*t*t,(0,0),0,[(1,2)])+gq(2,"y=(x-3)^2",lambda t:(t-3)**2,(3,0),3,[(0,9)])
    mm=lambda mx,mxx,mn,mnx:'<div style="align-self:flex-end;margin-bottom:2mm">'+''.join(f'<div style="margin-top:1mm">{h} {bl(v,26)}　$x=$ {bl(w,18)}</div>' for h,v,w in [("最大値",mx,mxx),("最小値",mn,mnx)])+'</div>'
    def mq(t,lines,m,g=1): return sub(t)+fr(lines,g)+mm(*m)
    def v(t,lines,ans,g=1): return sub(t)+fr(lines,g)+f'<div style="align-self:flex-end;margin:0 0 1mm">頂点 {bl(ans,30)}</div>'
    L2=(gq(3,"y=-(x+2)^2+5",lambda t:-(t+2)**2+5,(-2,5),-2,[(0,1)])+gq(4,"y=2x^2-8x+9",lambda t:2*(t-2)**2+1,(2,1),2,[(0,9)],[r"$y=2(x-2)^2+1$"])
      +big(4,'あるクラスの先生が，数学の自習プリントの中で以下の【問】を自習時間に出題した。','思・判・表')
      +'<div style="border:1pt solid #000;padding:1mm 3mm">【問】2次関数 $y=x^2-6x+8$ のグラフをどのように平行移動すると，2次関数 $y=x^2+2x+3$ のグラフに重なるか。</div>'
      +'<div style="font-size:10.5pt;line-height:1.45;margin:1mm 0">串間さんと福島さんは以下のように話し合って【問】の答を導き出そうと考えた。<br>＜二人の話し合い＞<br>'
      +''.join(f'<div style="padding-left:3em;text-indent:-3em">{n_}：{t}</div>' for n_,t in [("串間","そもそも，2次関数を「どのように平行移動する」なんて…。何て説明すればいいんだよぅ…。"),("福島","そういえば，授業の中で「平行移動を説明するときは，$x$ 軸方向と $y$ 軸方向に分けて説明するといいよって言われたね。」"),("串間","$x$ 軸方向と $y$ 軸方向にかぁ…。つまり，座標平面でいうところの横方向と縦方向ってことかっ！！"),("福島","でも，2次関数のグラフを横と縦に移動…イメージができない！"),("串間","それなら，<u>各グラフの頂点だけに着目して，座標の変化をたどればどうだろう？(＊)</u>グラフ全体の移動と同じ移動をしているはずだよね？"),("福島","串間さんの考え方ならうまく移動を追跡できそうだね！！")])
      +'この二人の生徒の考え方に沿って，以下の(1)〜(3)に答えよ。</div>'
      +v('(1)&ensp;2次関数 $y=x^2-6x+8$ の頂点の座標を求めよ。途中式も書け。',[r'$y=(x-3)^2-1$'],r"$(3,\ -1)$",.45)
      +v('(2)&ensp;2次関数 $y=x^2+2x+3$ の頂点の座標を求めよ。途中式も書け。',[r'$y=(x+1)^2+2$'],r"$(-1,\ 2)$",.45)
      +sub('(3)&ensp;下線(＊)と(1)，(2)の結果を踏まえて，以下の説明に適する値を空欄に埋めよ。')
      +f'<p style="line-height:2">「2次関数 $y=x^2-6x+8$ を，$x$ 軸方向に {bl("$-4$")}，$y$ 軸方向に {bl("$3$")} だけ平行移動することで，2次関数 $y=x^2+2x+3$ のグラフに重なる。」</p>')
    R2=(big(5,'次の2次関数の最大値または最小値を求めよ。また，そのときの $x$ の値も求めよ。（ない場合は「なし」と答えよ。）','思・判・表')
      +mq('(1)&ensp;$y=(x+5)^2-3$',[],("なし","","$-3$","$-5$"))+mq('(2)&ensp;$y=-(x-3)^2+8$',[],("$8$","$3$","なし",""))
      +big(6,'次の（　）内の定義域における2次関数の最大値・最小値をそれぞれ求めよ。また，そのときの $x$ の値も求めよ。','思・判・表')
      +mq(r'(1)&ensp;$y=(x+1)^2-5\quad(-2\leqq x\leqq 4)$',[r'頂点 $(-1,\ -5)$ は定義域内',r'$x=-2$ のとき $y=-4$，$x=4$ のとき $y=20$'],("$20$","$4$","$-5$","$-1$"),1.2)
      +mq(r'(2)&ensp;$y=-(x-4)^2+6\quad(0\leqq x\leqq 3)$',[r'軸 $x=4$ は定義域の右外',r'$x=3$ のとき $y=5$，$x=0$ のとき $y=-10$'],("$5$","$3$","$-10$","$0$"),1.2)
      +big(7,'2次関数 $y=x^2-2x+c$ は最小値7をとる。このとき，定数 $c$ の値を求めよ。','思・判・表')
      +fr([r'$y=(x-1)^2+c-1$',r'最小値が7より $c-1=7$　　$c=8$'])+f'<div style="align-self:flex-end;margin-bottom:2mm">$c=$ {bl("$8$",24)}</div>')
    return [(L1,R1),(L2,R2)]

def kou(s):
    q,sub,big,fr,tb,bl=s.q,s.sub,s.big,s.free,s.table,s.blank
    L1=(big(1,'以下の問いに答えよ。答のみを下の＜解答欄＞に記述せよ。必要があれば＜計算欄＞を用いてもよい。','知・技')
      +sub('(1)&ensp;次の2次方程式を解け。<br>　ⅰ）$x^2-7x+10=0$<br>　ⅱ）$x^2+4x+4=0$<br>　ⅲ）$3x^2-x-4=0$<br>　ⅳ）$2x^2-6x+3=0$')
      +sub('(2)&ensp;次の2次関数のグラフと $x$ 軸の共有点の $x$ 座標を求めよ。存在しない場合は「なし」と答えよ。<br>　ⅰ）$y=x^2-4x+3$<br>　ⅱ）$y=9x^2+6x+1$<br>　ⅲ）$y=-x^2+x-1$<br>　ⅳ）$y=-2x^2-3x+5$')
      +'<div>＜計算欄＞</div><div style="flex:1"></div><div>＜解答欄＞</div>'
      +tb([("(1)",[("ⅰ)","$x=2,\\ 5$"),("ⅱ)","$x=-2$")]),("(1)",[("ⅲ)",r"$x=-1,\ \dfrac{4}{3}$"),("ⅳ)",r"$x=\dfrac{3\pm\sqrt{3}}{2}$")]),("(2)",[("ⅰ)","$x=1,\\ 3$"),("ⅱ)",r"$x=-\dfrac{1}{3}$")]),("(2)",[("ⅲ)","なし"),("ⅳ)",r"$x=-\dfrac{5}{2},\ 1$")])]))
    bx=lambda i,w=22:f'<span style="display:inline-block;border:1pt solid #000;min-width:{w}mm;text-align:center;padding:0 2mm">({i})</span>'
    def cnt(i,eq,line,n_): return f'<div style="flex:1;display:flex;flex-direction:column">{sub(f"({i})&ensp;${eq}$")}{fr(line)}<div style="align-self:flex-end;margin:0 3mm 1mm">個数 {bl(n_,16)} 個</div></div>'
    pair=lambda a_,b_:f'<div style="display:flex;flex:1 1 0;min-height:0">{a_}{b_}</div>'
    R1=(big(2,'以下の文章の空欄(1)，(5)に当てはまる数式や言葉を＜解答欄＞に記述せよ。また，(2)〜(4)に当てはまる説明を下の＜選択肢＞①〜③から選んでそれぞれ答えよ。','知・技')
      +f'<div style="line-height:1.7">【文章】<br>　2次方程式 $ax^2+bx+c=0\\ (a\\neq 0)$ は，因数分解を用いることができない場合，解の公式<br><div style="text-align:center">$x=$ {bx(1,40)}</div>を用いて解くのが一般的である。<br>　ただし，(1)の根号 $\\sqrt{{\\ \\ }}$ の中が0以上である場合の解を実数解と呼ぶ。<br>　本来，2次方程式を解くことで，実数解の個数が調べられるが，(1)の根号の中の正負だけに着目すると，より簡単に個数を調べることができる。この根号の中を判別式といい，$D$ とおく。<br>　$D$ と実数解の個数の関係は以下の様になる。<br>　ⅰ）$D\\gt 0 \\iff$ {bx(2)}<br>　ⅱ）$D=0 \\iff$ {bx(3)}<br>　ⅲ）$D\\lt 0 \\iff$ {bx(4)}</div>'
      +'<div style="border:1pt dashed #000;padding:1mm 4mm;margin:1mm 0">＜選択肢＞<br>① 1つの実数解　② 異なる2つの実数解　③ 実数解なし</div>'+f'<div>特に，1つのときの実数解を {bx(5,18)} という。</div><div style="margin-top:1mm">＜解答欄＞</div>'
      +tb([("",[("(1)",r"$\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$")]),("",[("(2)","②"),("(3)","①"),("(4)","③")]),("",[("(5)","重解")])])
      +'<p style="margin-left:0">以下の問いについては途中式や考え方も記述すること。評価に入る。</p>'+big(3,'次の2次方程式の実数解の個数を求めよ。','知・技')
      +pair(cnt(1,"4x^2-3x+4=0",[r"$D=9-64=-55\lt 0$"],"$0$"),cnt(2,"16x^2-8x+1=0",[r"$D=64-64=0$"],"$1$"))
      +pair(cnt(3,"x^2-x-5=0",[r"$D=1+20=21\gt 0$"],"$2$"),cnt(4,"-3x^2-3x+7=0",[r"$D=9+84=93\gt 0$"],"$2$")))
    L2=(big(4,'以下の問いに答えよ。','思・判・表')
      +q('(1)&ensp;2次方程式 $2x^2-2x+k=0$ が異なる2つの実数解をもつような定数 $k$ の値の範囲を求めよ。',[r'$D=4-8k\gt 0$',r'$k\lt\dfrac{1}{2}$'])
      +q('(2)&ensp;2次関数 $y=-4x^2+2x+k$ のグラフが $x$ 軸と共有点をもたないような定数 $k$ の値の範囲を求めよ。',[r'$D=4+16k\lt 0$',r'$k\lt -\dfrac{1}{4}$'])
      +big(5,'次の2次不等式を解け。','思・判・表')
      +q(r'(1)&ensp;$x^2+4x-5\lt 0$',[r'$(x+5)(x-1)\lt 0$',r'$-5\lt x\lt 1$'],.6)
      +q(r'(2)&ensp;$3x^2-11x+6\geqq 0$',[r'$(3x-2)(x-3)\geqq 0$',r'$x\leqq\dfrac{2}{3},\ \ 3\leqq x$'],.7)
      +q(r'(3)&ensp;$x^2+3x+1\leqq 0$',[r'$x^2+3x+1=0$ の解は $x=\dfrac{-3\pm\sqrt{5}}{2}$',r'$\dfrac{-3-\sqrt{5}}{2}\leqq x\leqq\dfrac{-3+\sqrt{5}}{2}$'],.8)
      +q(r'(4)&ensp;$-x^2-x+2\lt 0$',[r'$x^2+x-2\gt 0$　　$(x+2)(x-1)\gt 0$',r'$x\lt -2,\ \ 1\lt x$'],.7))
    R2=(q(r'(5)&ensp;$x^2-8x+16\lt 0$',[r'$(x-4)^2\lt 0$　　解なし'],.6)+q(r'(6)&ensp;$x^2+4x+4\geqq 0$',[r'$(x+2)^2\geqq 0$　　すべての実数'],.6)
      +q(r'(7)&ensp;$x^2+2x+4\gt 0$',[r'$(x+1)^2+3\gt 0$　　すべての実数'],.8)
      +big(6,'グラフが次の条件を満たす放物線になるような2次関数を求めよ。','思・判・表')
      +q(r'(1)&ensp;頂点が点 $(3,\ -1)$ で，点 $(5,\ 7)$ を通る。',[r'$y=a(x-3)^2-1$ とおく',r'$7=4a-1$ より $a=2$',r'$y=2(x-3)^2-1$'],1)
      +q(r'(2)&ensp;3点 $A(1,\ 3),\ B(0,\ -2),\ C(-1,\ -3)$ を通る。',[r'$y=ax^2+bx+c$ とおく',r'$a+b+c=3,\ c=-2,\ a-b+c=-3$',r'$a=2,\ b=3$',r'$y=2x^2+3x-2$'],1.3))
    return [(L1,R1),(L2,R2)]

build("k1_fukkou_r8_0930", "令和8年度　2学期中間考査【前段】　9/30（水）", zen)
build("k1_fukkou_r8_1001", "令和8年度　2学期中間考査【後段】　10/1（木）", kou)
