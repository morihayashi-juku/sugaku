"""中1の計算の途中式を自動で作る（解答・解説用）

  num_steps("7*14-(4+9)")  -> ["98-(4+9)", "98-13", "85"]
  moji_steps("3(x+3)+8(x-4)") -> ["3x+9+8x-32", "3x+8x+9-32", "11x-23"]

式の書き方は mathlib.fm と同じ（* × ／ / ÷ ／ {a|b} 分数 ／ ^ 2乗 ／ (+5) (-7) 符号つきの数）。
1行に1つのきまり：( ) の中 → 2乗 → ×÷（左から）→ ＋−（左から）。
分数のたし算・ひき算は 通分 → 計算 → 約分、わり算は 逆数のかけ算 → 計算 → 約分。
符号つきの数のたし算・ひき算は、まず ( ) をはずした式にする。
"""
from decimal import Decimal
from fractions import Fraction as Fr
from math import gcd, lcm


# ------------------------------------------------------------ 数の式
class Num:
    def __init__(self, n, d=1, dec=False, paren=False, plus=False):
        self.n, self.d, self.dec, self.paren, self.plus = n, d, dec, paren, plus

    @property
    def v(self):
        return Fr(self.n, self.d)


class Bin:
    def __init__(self, op, l, r, paren=False):
        self.op, self.l, self.r, self.paren = op, l, r, paren


class Neg:          # -3^2 の「−」
    def __init__(self, x):
        self.x = x


def parse(s):
    s = s.replace(" ", "")
    pos = 0

    def peek():
        return s[pos] if pos < len(s) else ""

    def eat(c=None):
        nonlocal pos
        ch = s[pos]
        assert c is None or ch == c, (s, pos, c)
        pos += 1
        return ch

    def number():
        nonlocal pos
        st = pos
        while peek().isdigit() or peek() == ".":
            pos += 1
        t = s[st:pos]
        if "." in t:
            f = Fr(Decimal(t))
            return Num(f.numerator, f.denominator, dec=True)
        return Num(int(t))

    def atom():
        if peek() == "{":
            eat("{"); a = number(); eat("|"); b = number(); eat("}")
            return Num(a.n, b.n)
        if peek() == "(":
            eat("(")
            if peek() in "+-":
                sg = eat()
                if peek().isdigit() or peek() == "{":
                    x = atom()
                    if peek() == ")":
                        eat(")")
                        x.n = -x.n if sg == "-" else x.n
                        x.paren, x.plus = True, sg == "+"
                        return x
                    raise ValueError(s)
            e = expr()
            eat(")")
            e.paren = True
            return e
        return number()

    def power():
        b = atom()
        if peek() == "^":
            eat("^")
            e = number()
            return Bin("^", b, e)
        return b

    def factor():
        if peek() == "-":
            eat("-")
            x = power()
            if isinstance(x, Num):
                x.n = -x.n
                return x
            return Neg(x)
        return power()

    def term():
        x = factor()
        while peek() in ("*", "/"):
            op = eat()
            x = Bin(op, x, power())
        return x

    def expr():
        x = term()
        while peek() in ("+", "-"):
            op = eat()
            x = Bin(op, x, term())
        return x

    e = expr()
    assert pos == len(s), (s, pos)
    return e


def nstr(x, first):
    """数の書き方。負の数は式のとちゅうなら ( ) をつける"""
    if x.dec:
        f = Fr(x.n, x.d)
        t = format((Decimal(f.numerator) / Decimal(f.denominator)).normalize(), "f")
    elif x.d == 1:
        t = str(abs(x.n)) if x.n < 0 else str(x.n)
        t = ("-" + t) if x.n < 0 else t
    else:
        t = ("-" if x.n < 0 else "") + f"{{{abs(x.n)}|{x.d}}}"
    if x.paren:
        return f"({'+' if x.plus and x.n > 0 else ''}{t})"
    if x.n < 0 and not first:
        return f"({t})"
    return t


def render(e, first=True):
    if isinstance(e, Num):
        return nstr(e, first)
    if isinstance(e, Neg):
        return "-" + render(e.x, False)
    if e.op == "^":
        return render(e.l, first) + "^" + str(e.r.n)
    t = render(e.l, first and not e.paren) + e.op + render(e.r, False)
    return f"({t})" if e.paren else t


def only_addsub(e):
    if isinstance(e, Num):
        return True
    if isinstance(e, Bin) and e.op in "+-":
        return only_addsub(e.l) and only_addsub(e.r)
    return False


def has_paren_num(e):
    if isinstance(e, Num):
        return e.paren
    if isinstance(e, Bin):
        return has_paren_num(e.l) or has_paren_num(e.r)
    return False


def flat_terms(e, sign=1):
    """＋−だけの式 → [(符号つきの数)]"""
    if isinstance(e, Num):
        return [Num(sign * e.n, e.d, e.dec)]
    s2 = sign if e.op == "+" else -sign
    return flat_terms(e.l, sign) + flat_terms(e.r, s2)


def terms_str(ts):
    out = ""
    for i, t in enumerate(ts):
        a = Num(abs(t.n), t.d, t.dec)
        out += (("-" if t.n < 0 else "") if i == 0 else ("-" if t.n < 0 else "+")) + nstr(a, True)
    return out


def ready(e):
    return isinstance(e, Bin) and isinstance(e.l, Num) and isinstance(e.r, Num) and e.op != "^" or \
        (isinstance(e, Bin) and e.op == "^" and isinstance(e.l, Num))


def calc(op, a, b):
    dec = a.dec or b.dec
    if op == "+": v = a.v + b.v
    elif op == "-": v = a.v - b.v
    elif op == "*": v = a.v * b.v
    else: v = a.v / b.v
    if op in "+-" and not dec and (a.d > 1 or b.d > 1):
        if a.d == b.d:      # 分母がそろっていれば、約分しないで書く
            n = a.n + b.n if op == "+" else a.n - b.n
            return Num(n, a.d)
    if op == "*" and not dec and (a.d > 1 or b.d > 1):
        return Num(a.n * b.n, a.d * b.d)
    return Num(v.numerator, v.denominator, dec)


def step_once(e, cls):
    """cls の計算をできるところ全部1回ずつ"""
    done = [False]

    def go(x):
        if isinstance(x, Neg):
            y = go(x.x)
            if isinstance(y, Num):
                return Num(-y.n, y.d, y.dec)
            return Neg(y)
        if not isinstance(x, Bin):
            return x
        if ready(x) and x.op in cls:
            done[0] = True
            if x.op == "^":
                v = x.l.v ** x.r.n
                return Num(v.numerator, v.denominator)
            a, b = norm(x.l), norm(x.r)
            return calc(x.op, a, b)
        l = go(x.l)
        if cls != "+-" or not done[0]:      # ＋−は左から1つずつ
            r = go(x.r)
        else:
            r = x.r
        return Bin(x.op, l, r, x.paren)
    out = go(e)
    return out, done[0]


def norm(x):
    """約分してから次の計算に使う"""
    if x.d == 1 or x.dec:
        return Num(x.n, x.d, x.dec)
    f = Fr(x.n, x.d)
    return Num(f.numerator, f.denominator)


def find(e, pred):
    if pred(e):
        return True
    if isinstance(e, Bin):
        return find(e.l, pred) or find(e.r, pred)
    if isinstance(e, Neg):
        return find(e.x, pred)
    return False


def recip_step(e):
    """分数のわり算 → 逆数のかけ算（1回でぜんぶ）"""
    ch = [False]

    def go(x):
        if isinstance(x, Bin):
            l, r = go(x.l), go(x.r)
            if x.op == "/" and isinstance(r, Num) and (r.d > 1 or (isinstance(l, Num) and l.d > 1 and not l.dec)) and not r.dec:
                ch[0] = True
                return Bin("*", l, Num(r.d * (1 if r.n > 0 else -1), abs(r.n)), x.paren)
            return Bin(x.op, l, r, x.paren)
        return x
    out = go(e)
    return out, ch[0]


def num_steps(s):
    e = parse(s)
    steps = []

    def push(x):
        t = render(x)
        if t != (steps[-1] if steps else s):
            steps.append(t)

    # 分数のわり算 → 逆数のかけ算
    e2, ch = recip_step(e)
    if ch:
        e = e2
        push(e)
    for _ in range(30):
        if isinstance(e, Num):
            break
        if only_addsub(e):
            ts = flat_terms(e)
            if terms_str(ts) != render(e):
                e = parse(terms_str(ts))         # ( ) をはずす
                push(e)
            if any(t.d > 1 for t in ts) and not any(t.dec for t in ts):
                L = 1
                for t in ts:
                    L = lcm(L, norm(t).d)
                ts2 = [Num(t.v.numerator * (L // t.v.denominator), L) for t in ts]
                if any(t.d != L for t in ts):
                    steps.append(terms_str(ts2))     # 通分
                tot = sum(t.n for t in ts2)
                e = Num(tot, L)
                push(e)
                break
            e, _ = step_once(e, "+-")
            push(e)
            continue
        for cls in ("^", "*/", "+-"):
            e2, done = step_once(e, cls)
            if done:
                e = e2
                push(e)
                break
        else:
            raise ValueError(s)
    if isinstance(e, Num) and e.d > 1 and not e.dec and gcd(e.n, e.d) > 1:
        e = norm(e)
        push(e)           # 約分
    return steps


def num_value(s):
    e = parse(s)
    st = num_steps(s)
    return st[-1] if st else render(e)


# ------------------------------------------------------------ 文字式（1次式）
def moji_steps(s, var):
    s = s.replace(" ", "")
    pos = 0

    def peek():
        return s[pos] if pos < len(s) else ""

    def eat(c=None):
        nonlocal pos
        ch = s[pos]
        assert c is None or ch == c, (s, pos, c)
        pos += 1
        return ch

    def number():
        nonlocal pos
        st = pos
        while peek().isdigit():
            pos += 1
        return Fr(int(s[st:pos]))

    def factor():
        """[(係数, 文字か None)] の並び（まだまとめない）"""
        if peek() == "(":
            eat("(")
            x = expr()
            eat(")")
            return x
        if peek() == "-":
            eat("-")
            return [(-c, v) for c, v in factor()]
        if peek() == var:
            eat(var)
            return [(Fr(1), var)]
        c = number()
        if peek() == var:
            eat(var)
            return [(c, var)]
        if peek() == "(":
            return [(c * k, v) for k, v in factor()]
        return [(c, None)]

    def term():
        x = factor()
        while peek() in ("*", "/"):
            op = eat()
            y = factor()
            if op == "*":
                if len(y) == 1 and y[0][1] is None:
                    x = [(c * y[0][0], v) for c, v in x]
                else:
                    assert len(x) == 1 and x[0][1] is None
                    x = [(x[0][0] * c, v) for c, v in y]
            else:
                assert len(y) == 1 and y[0][1] is None
                x = [(c / y[0][0], v) for c, v in x]
        return x

    def expr():
        x = term()
        while peek() in ("+", "-"):
            op = eat()
            y = term()
            x = x + (y if op == "+" else [(-c, v) for c, v in y])
        return x

    ts = expr()
    assert pos == len(s)

    def show(ts):
        out = ""
        for i, (c, v) in enumerate(ts):
            assert c.denominator == 1
            c = int(c)
            body = (var if abs(c) == 1 else f"{abs(c)}{var}") if v else str(abs(c))
            out += ("-" if c < 0 else "") + body if i == 0 else ("-" if c < 0 else "+") + body
        return out or "0"

    k = sum(c for c, v in ts if v)
    n = sum(c for c, v in ts if not v)
    fin = [(k, var)] if k else []
    if n:
        fin.append((n, None))
    steps = []
    a = show(ts)
    if a != s:
        steps.append(a)
    g = [t for t in ts if t[1]] + [t for t in ts if not t[1]]
    b = show(g)
    final = show(fin)
    if b != (steps[-1] if steps else s) and b != final and len(ts) > len(fin):
        steps.append(b)
    if final != (steps[-1] if steps else s):
        steps.append(final)
    return steps


if __name__ == "__main__":
    for q in ["8+9*11", "7*14-(4+9)", "(13+7)/2*6", "2*(13+4)-14", "13-6*15/10", "1.4+3.2+2.6", "1.8/5", "4.5*2-2.5",
              "{1|2}+{3|8}-{1|6}", "{5|8}-{1|8}", "{4|5}/{1|4}", "{3|4}/{2|3}*{2|3}", "7*{3|7}", "{5|6}/5", "{2|3}*{1|10}",
              "(+5)+(-9)", "(-7)-(+3)", "-2-3+4", "5-(+9)-(-3)", "(-3)^2-2", "-4^2+5", "6-3*(-3)", "(-9)/3*(-9)",
              "(-3)*(+3)*(+3)", "(+12)/4-9", "(-4)*(5-9)"]:
        print(q, "→", " = ".join(num_steps(q)))
    for q, v in [("3(x+3)+8(x-4)", "x"), ("2a-8-7a+8", "a"), ("(16x-12)/4", "x"), ("-(x-5)", "x"), ("2a*(-2)", "a"),
                 ("2(5a+6)-(4a-5)", "a"), ("4x+7x", "x"), ("3*4x", "x"), ("6a/3", "a"), ("2x+3+4x-1", "x")]:
        print(q, "→", " = ".join(moji_steps(q, v)))
