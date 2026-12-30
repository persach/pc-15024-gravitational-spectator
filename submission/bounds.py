"""PC-15024. Author checks for the joint bounds and the radiative loss."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def bracket(x, places=22):
    """Outward decimal endpoints of a nonnegative rational."""
    assert x >= 0
    scale = 10**places
    def fmt(n):
        return f"{n//scale}.{n%scale:0{places}d}"
    return "[" + fmt(x*scale//1) + ", " + fmt(-((-x)*scale//1)) + "]"


def sqrt_bounds(x, places=36):
    assert x >= 0
    scale = 10**places
    n = isqrt(x*scale**2//1)
    lo = F(n, scale)
    return lo, lo if lo**2 == x else F(n+1, scale)


def pauli_diagonals():
    # Gaussian integers. Every intermediate complex component is an exact
    # integer of magnitude below 1024. P is stored as 4P.
    I = ((1, 0), (0, 1))
    X = ((0, 1), (1, 0))
    Y = ((0, -1j), (1j, 0))
    Z = ((1, 0), (0, -1))
    R = range(4)
    def kron(a, b):
        return [[a[i//2][j//2]*b[i%2][j%2] for j in R] for i in R]
    def mul(a, b):
        return [[sum(a[i][k]*b[k][j] for k in R) for j in R] for i in R]
    ops = [((q, I), (I, q)) for q in (X, Y, Z)]
    ops += [((X, Y), (Y, Z)), ((Y, X), (Z, Y))]
    ps = []
    for (left, right), third, sign in zip(ops, [(X,X),(Y,Y),(Z,Z),(Z,X),(X,Z)], (1,1,1,-1,-1), strict=True):
        a, b = kron(*left), kron(*right)
        ab = mul(a, b)
        assert ab == mul(b, a)
        assert ab == [[sign*x for x in row] for row in kron(*third)]
        for s, t in product((-1, 1), repeat=2):
            p = [[(i == j)+s*a[i][j]+t*b[i][j]+s*t*ab[i][j]
                  for j in R] for i in R]
            assert sum(p[i][i] for i in R) == 4
            pp = mul(p, p)
            for i, j in product(R, repeat=2):
                assert p[i][j] == p[j][i].conjugate() and pp[i][j] == 4*p[i][j]
            ps.append(p)
    for i, j, k, l in product(R, repeat=4):
        assert sum(p[i][j]*p[k][l] for p in ps) == 16*(
            (i == j and k == l) + (i == l and k == j))
    print("Pauli design: 20 rank-one tests, 256 moment entries OK")
    return [[F(int(p[i][i].real), 4) for i in R] for p in ps]


def examples():
    diags = pauli_diagonals()
    # Sum the terms of the one-branch probability in §3.2 before /20.
    # These four identities give 4 + S_0, coefficient by coefficient.
    assert sum(p[0]**2 for p in diags) == 2
    assert sum((1-p[0])**2 for p in diags) == 12
    assert sum(p[0]*(1-p[0]) for p in diags) == 3
    assert sum(p[0]*p[1] for p in diags) == 1
    print("Both mixed triples have negative product sign. Score moments 2, 12, 3, 1 OK")
    # Direct pure-state survival. Return amplitudes for each L_j after
    # transpose have the common phase conjugate to r_0 r_j.
    for m, c, q in [(F(1), F(0), F(1, 27)), (F(1, 2), F(61, 500), F(1, 60))]:
        assert 0 <= m <= 1 and 0 <= q <= 1 and c*c <= 1-m
        intervals = []
        for end in (0, 1):
            t = sqrt_bounds(1-q)[end]
            l = sqrt_bounds(m/3)[end] + sqrt_bounds(q)[end]
            success = sum((c*p[0]+t*(1-p[0]))**2 +
                          (1-m-c*c)*p[0]*p[1] +
                          l*l*p[0]*sum(p[1:]) for p in diags)/20
            intervals.append((1-success)/4)
        lo, hi = intervals[::-1]
        scores = [(c+3*sqrt_bounds(1-q)[i])**2 +
                  2*sqrt_bounds(3*m*q)[i] for i in (0, 1)]
        assert lo <= (16-scores[0])/80 and hi >= (16-scores[1])/80
        assert bracket(lo, 18) == bracket(hi, 18)
        print(f"m={m}, c={c}, q={q}: e in {bracket(lo, 18)}")
        if m == 1:
            assert 9*(1-q)+2*F(1, 3) == F(28, 3)
            assert lo <= F(1, 12) <= hi and hi-lo < F('1e-32')
            assert c == 0 and 3*m*q == F(1, 9)
            print("Exact plateau e=1/12, D=1")
        else:
            eps, d = F(61, 800), F(99, 100)
            assert F('0.076162673308596980') < lo <= hi < F('0.076162673308596981')
            assert hi < eps and c*c < (1-d)*(1+d-m) and m < d
            assert sqrt_bounds(16-80*eps)[0]-3 > sqrt_bounds(1-d*d)[1]
            print("e < 61/800 and D > 99/100 > f(61/800)")
    # The unique crossing of a(3+a)^2 and 1+sqrt(1-a^2).
    l, h = F(0), F(1)
    for _ in range(90):
        a = (l+h)/2
        y = a*(3+a)**2-1
        if y < 0 or y*y < 1-a*a:
            l = a
        else:
            h = a
    el, eh = (16-(3+h)**2)/80, (16-(3+l)**2)/80
    assert F("0.072466624298157167") < el <= eh < F("0.072466624298157168")
    print("epsilon_* in", bracket(el, 19))
    assert bracket(el, 19) == bracket(eh, 19)
    assert 0 < el < eh < F(61, 800) < F(1, 12) < F(7, 80)
    l, h = F(0), F(1)
    for _ in range(90):
        d = (l+h)/2
        if 9*(1-d) >= d*d*(1+d):
            l = d
        else:
            h = d
    left = (16-(3+sqrt_bounds(1-l*l)[1])**2)/80
    right = (16-(3+sqrt_bounds(1-h*h)[0])**2)/80
    assert bracket(left, 19) == bracket(right, 19) and right < el
    print("decomposable equality guaranteed through a budget in", bracket(left, 19))


def geometry():
    margin = 14+2*F(9, 4)
    windows = [(14000, 36000), (66000, 88000)]
    assert 6-2*F(9, 4) > 0
    assert windows[1] == tuple(t+52000 for t in windows[0])
    assert windows[1] == tuple(102000-t for t in reversed(windows[0]))
    def counts(delay):
        v = []
        for start, end in windows:
            inside = delay+1000 <= start-margin and end+margin <= delay+101000
            assert inside != (end+margin < delay)
            v.append(int(inside))
        return v
    def coeff(delay, p):
        a, b = counts(delay)
        return F(a+p*b, 2), -F(1+p, 2)
    assert counts(0) == [1, 1] and counts(50000) == [0, 1]
    assert [coeff(s, p) for s, p in product((0, 50000), (1, -1))] == [
        (1, -1), (0, 0), (F(1, 2), -1), (F(-1, 2), 0)]
    print("Travel margin", margin, "and four directed coefficient pairs OK")


def poly_rms_square():
    # Integral on [0,1] of ((a a')'')^2. Coefficients in ascending powers.
    def der(p):
        return [i*p[i] for i in range(1, len(p))]
    def mul(p, q):
        r = [0]*(len(p)+len(q)-1)
        for i, x in enumerate(p):
            for j, y in enumerate(q):
                r[i+j] += x*y
        return r
    a = [1, 0, 0, 10, -15, 6]
    ddh = der(der(mul(a, der(a))))
    return sum(F(v, i+1) for i, v in enumerate(mul(ddh, ddh)))


def radiation():
    beta, mu, tau = F(808282629, 1851687500), F(1, 10000), 1000
    v, A, J, K = F(15, 8*tau), F(15, tau**2), F(60, tau**3), F(360, tau**4)
    p = 1-v
    h0, h1, h2, h3 = 2*v, v*v+2*A, 3*v*A+2*J, 3*A*A+4*v*J+2*K
    b1 = h1/p**2+h0*A/p**3
    rem = (3*h1*A+h0*J)/p**4+3*h0*A**2/p**5
    b2 = h2/p**3+rem
    b3 = (h3/p**4+(6*h2*A+4*h1*J+h0*K)/p**5
          +(15*h1*A*A+10*h0*A*J)/p**6+15*h0*A**3/p**7)
    a0 = 4*(1-F(2, 3)+F(1, 5))
    a1 = 4*(F(1, 2)-F(2, 4)+F(1, 6))
    a2 = 4*(F(1, 3)-F(2, 5)+F(1, 7))
    assert (a0, a1, a2) == (F(32, 15), F(2, 3), F(32, 105))
    gamma = beta*a0*tau*(1+v)*b1*b2
    old = 16*mu**2*gamma
    assert gamma < F("6.517e-9")
    for cap in (old, 16*mu**2*F('6.517e-9')):
        assert 2*cap/5 < F('4.171e-16') and cap/2 < F('5.214e-16')
    print("single upper", bracket(gamma, 27))
    print("Triangle upper", bracket(old, 34))
    w0, w1 = F(1, 200000), F(1, 100000)
    assert (11000+F(9, 4))*w1 < F(1, 5)
    assert 4*F(1, 2)*w1 < 1 and 26000*w1 < 1
    assert 3*20000 == 2*30000
    low = (beta*mu**2/(16*F(22, 7))*F(9, 16)*(30000*26000)**2
           * (w1**10-w0**10)/10)
    high = beta*mu**2*64*a1*tau*(1+v)*b2**2
    assert F("2.96e-44") < low < high < F("8.017e-18")
    assert low/5 > F("5.92e-45") and low/4 > F("7.4e-45")
    assert high*2/5 < F("3.207e-18") and high/2 < F("4.009e-18")
    print("Low-band lower", bracket(low, 55))
    print("Spatial upper", bracket(high, 34))
    print("Spatial subtraction and low-frequency band checks passed")

    # Four zero-mean pieces. Angular integrals are a0*pi, a1*pi, a2*pi.
    length = 1013
    assert tau+4+F(1, 2)+8 <= length < min(21000, 52000-21000)
    assert tau*(1-v) > 8
    pi_lo = F(314, 100)
    below = beta*mu**2*F(1, 4)*4*720*24**2*pi_lo*a2 / length**6
    integral = poly_rms_square()
    assert integral == F(1951680,1001)
    print("Ramp polynomial integral", integral)
    H = sqrt_bounds(tau*(1+v))[1]*(sqrt_bounds(integral)[1]/(tau**3*p**3)+rem)
    Jdiff = sqrt_bounds(16*b2*b2+64*tau*(1+v)*b3*b3)[1]
    above = beta*mu**2*16*a1*H*Jdiff
    assert low < below < above < high/2 < old
    assert F("1.603e-21") < below and above < F("6.510e-20")
    assert F("6.412e-22") < below*(1-above/2)*2/5 and above*2/5 < F("2.604e-20")
    assert F("8.015e-22") < below*(1-above/2)/2 and above/2 < F("3.255e-20")
    print("Four-ramp lower", bracket(below, 36))
    print("Four-ramp upper", bracket(above, 36))
    for label, factor in [('e', F(2, 5)), ('D', F(1, 2))]:
        print("Four-ramp", label, "lower", bracket(factor*below*(1-above/2), 36))
        print("Four-ramp", label, "upper", bracket(factor*above, 36))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all certificates are checked.")
    examples()
    geometry()
    radiation()
    print("Joint bounds and radiation checks passed")
