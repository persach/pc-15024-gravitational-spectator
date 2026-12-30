"""Exact rational certificate for PC-15024, §9.4 and §9.5. Python >=3.10, standard library.
All bounds printed with outward rounding. Inputs are literals in this file.
"""
from fractions import Fraction as F
from math import factorial
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O")

a0, a1, radius = 1, 2, F(1,4)
D, near, far = 20, 6, 14
T, r, tau = 100000, 20000, 1000
centers, delays = (25000, 77000), (0, 50000)
beta, mu, eta_min = F(808282629,1851687500), F(1,10000), F(9,10)
n, scale = 8192, 10**22

def out(x, p=13, upper=False):
    m = 10**p
    k = -((-x*m)//1) if upper else (x*m)//1
    return ("-" if k < 0 else "") + str(abs(k)//m) + "." + str(abs(k)%m).zfill(p)

def interval(label, l, u, p=13):
    assert 0 <= l <= u
    print(label, "[" + out(l,p) + ", " + out(u,p,True) + "]")

def h(d, x, y=2):
    # Signed endpoint expression for a deformation from 1 to x against 1 to y.
    def j(a,b):
        return 2*d/(F(d*d)-(a-b)**2)+2*d/(F(d*d)-(a+b)**2)
    return j(x,y)-j(x,1)-j(1,y)+j(1,1)

def h_direct(d, x, y=2):
    pts = lambda z: [(i*u,s) for i in (-1,1) for u,s in ((z,1),(1,-1))]
    return sum(s*t/(F(d)+u-v) for u,s in pts(x) for v,t in pts(y))

def ramp(d):
    # Floor individually. The exact right sum minus left sum is h(d,2)/n.
    total, last = 0, F(0)
    for k in range(n):
        u = F(k,n)
        a = 1 + u**3*(10+u*(-15+6*u))
        x = h(d,a)
        assert last <= x <= h(d,2)
        if k % 256 == 0:
            assert x == h_direct(d,a)
        total += (scale*x)//1
        last = x
    lo = F(total,n*scale)
    return lo, lo + F(1,scale)+h(d,2)/n, total

def series(d, order=56):
    """Direct integral of the four varying endpoint pairs with a geometric remainder."""
    # The polynomial at a signed endpoint is (1 +/- y)+10t^3-15t^4+6t^5.
    # Each sign pair contributes 2/d times the even powers divided by d^(2k).
    fixed = lambda y: 2*d/(F(d*d)-(1-y)**2)+2*d/(F(d*d)-(1+y)**2)
    def j_average(y):
        j = F(0)
        for offset in (1-y,1+y):
            coeff = [1]
            for k in range(2*order+1):
                if k%2 == 0:
                    integ = sum(F(c,i+1) for i,c in enumerate(coeff))
                    j += 2*integ/(d**(k+1))
                if k < 2*order:
                    nxt = [0]*(len(coeff)+5)
                    for i,c in enumerate(coeff):
                        nxt[i] += c*offset
                        nxt[i+3] += c*10
                        nxt[i+4] -= c*15
                        nxt[i+5] += c*6
                    coeff = nxt
        x = F((2+y)**2,d*d)
        assert 0 < x <= F(4,9)
        return j, F(4,d)*x**(order+1)/(1-x)
    j2,e2 = j_average(2)
    j1,e1 = j_average(1)
    a = j2-j1-fixed(2)+fixed(1)
    return a-e1,a+e2

def sin_bound(x, last):
    assert 0 <= x < 1
    return sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(last+1))

def cos_bound(x, last):
    assert 0 <= x < 1
    return sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(last+1))

def housing():
    assert D == far + near and min(near,far-near) > 2*(a1+radius)
    assert centers[0]+centers[1] == T+2*tau
    # Max travel incl. spherical profiles. Plus time or minus time.
    reach = far+2*(a1+radius)
    assert reach == F(37,2)
    windows = [(c-r//2-tau,c+r//2+tau) for c in centers]
    assert windows == [(14000,36000),(66000,88000)]
    for s in delays:
        for i,(l,u) in enumerate(windows):
            if s and not i:
                assert u+reach < s
            else:
                assert l-reach > s+tau and u+reach < s+tau+T
    print("centers", (0,near,far,D), "windows", windows, "max travel R-path", reach)
    print("s=0 both contained, s=50000 first disjoint from right program, second contained")

def base():
    v, acc, jerk = F(15,8*tau),F(15,tau**2),F(60,tau**3)
    p = 1-v
    g0,g1,g2 = 2*v,v*v+2*acc,3*v*acc+2*jerk
    b1 = g1/p**2+g0*acc/p**3
    b2 = g2/p**3+(3*g1*acc+g0*jerk)/p**4+3*g0*acc**2/p**5
    noise = F(32,15)*beta*tau*(1+v)*b1*b2
    assert noise == F(118731557786930129276928,18219588684808091835416881330625)
    assert 0 < noise < F("6.517e-9")
    assert h(D,2) == h_direct(D,2) == F(29627,411863760)
    rate = beta*h(D,2)
    assert rate*T == F(157,50)
    # PC-2474 (15) and PC-15022 (7).
    tail = 32*beta*v*2*3/(D-4)**3
    print("beta", beta, "mu", mu, "v_max", v, "gamma_max", noise)
    for s in delays:
        lo = rate*(T-s-2*radius-3*(D+4))-tail
        hi = rate*(T+2*tau+2*radius-max(0,s-D-4)+2*(D+4))+tail
        interval("path response s="+str(s), lo,hi)
        if not s:
            assert F("3.13768") < lo < hi < F("3.20437")
            err = max(F(22,7)-lo,hi-F(157,50))
            wbase = 2*eta_min*(1-noise)*(1-err**2/8)
            assert wbase > F("1.799")
        else:
            assert F("1.56768") < lo < hi < F("1.63513")
    delta = 16*mu**2*noise
    print("max 1-nu for ideal return", out(delta,23,True))
    assert delta < F("1.043e-15")
    return delta, noise, wbase

def angle():
    bounds, panels = {}, {}
    print("monotone panels", n, "floor scale", scale)
    for d,expected in [(near,F(169,2520)),(far,F(5617,12252240))]:
        assert h(d,2) == expected == h_direct(d,2)
        left,right,m = ramp(d)
        lo,hi = series(d)
        assert left <= lo <= hi <= right and hi-lo < F("1e-19")
        print("d",d,"h",expected,"floor sum",m)
        interval("panel mean",left,right)
        interval("series mean through power 112",lo,hi,21)
        panels[d] = tuple(beta*(r*expected+2*tau*x) for x in (left,right))
        bounds[d] = tuple(beta*(r*expected+2*tau*x) for x in (lo,hi))
        interval("K"+str(d), *bounds[d])
    l = mu*(bounds[near][0]-bounds[far][1])
    u = mu*(bounds[near][1]-bounds[far][0])
    assert 0 < l < u < F(1,10)
    pl = mu*(panels[near][0]-panels[far][1])
    pu = mu*(panels[near][1]-panels[far][0])
    assert F("0.0606503077381") <= pl <= l <= u <= pu <= F("0.0606510273205")
    assert F("0.06065066752930341619") <= l <= u <= F("0.06065066752930341620")
    interval("panel theta",pl,pu,13)
    interval("theta",l,u,20)
    return l,u

def settings(l,u,delta,noise,wbase):
    print("Ideal final R records. A records each >= 9/10. Angles in radians.")
    # The outer decimal intervals in the four-setting table.
    table = {
        ("repeat",0): ("0.00146959808832","0.00146959808833","0.06061349041925","0.06061349041927"),
        ("echo",0): ("0","4.171e-16","0","5.214e-16"),
        ("repeat",50000): ("0.00110253664359","0.00110253664360","0.06061349041925","0.06061349041927"),
        ("echo",50000): ("0.00036773759943","0.00036773759944","0.03032068598480","0.03032068598482")
    }
    # t_ab = theta*(k1*a+k2*b), (a,b) = (right,left).
    for mode,s,k1,k2 in [("repeat",0,F(1),-1),("echo",0,F(0),0),
                          ("repeat",50000,F(1,2),-1),("echo",50000,F(-1,2),0)]:
        print(mode,"s="+str(s),"coefficients",k1,k2)
        amps = [abs(k1*a+k2*b) for a,b in product([0,1],repeat=2)]
        assert sum((k*u)**2 for k in amps) < 2 and max(amps)*2*u < F(1,2)
        el = sum(sin_bound(k*l,3)**2 for k in amps)/5
        eu = sum(sin_bound(k*u,4)**2 for k in amps)/5+F(2,5)*delta
        kmax=max(amps)
        if kmax:
            dl = (1-delta)*sin_bound(kmax*l,3)
            z = sin_bound(kmax*u,4)
            du = z+delta/(4*z)   # sqrt(z^2+delta/2)
            assert 0 < dl <= du and du-dl < F("1e-14")
            interval("  e",el,eu,16)
            interval("  D",dl,du,16)
            # Fixed Y quadrature after preparing a cross-sign plus.
            interval("  |<Y_R>| max", (1-delta)*sin_bound(2*kmax*l,3),
                     sin_bound(2*kmax*u,4))
        else:
            dl, du = F(0), delta/2
            interval("  e",el,eu,22)
            interval("  D",F(0),delta/2,22)
        e0, e1, d0, d1 = map(F, table[mode,s])
        assert e0 <= el <= eu <= e1 and d0 <= dl <= du <= d1
        low = [cos_bound(abs(k)*u,3) for k in (k1,k2)]
        high = [cos_bound(abs(k)*l,4) for k in (k1,k2)]
        for idx in (0,1):
            interval("  edge factor "+str(idx+1),low[idx],high[idx])
        interval("  H",eta_min*(1-noise)*sum(low),sum(high))
        loss_l, loss_u = eta_min*(1-noise)*(2-sum(high)), 2-sum(low)
        interval("  H0-H",loss_l,loss_u)
        assert min(low) > 0
        if mode == "repeat" and s == 0:
            assert F("0.0033095") < loss_l <= loss_u < F("0.0036775")
            assert wbase*low[0] > F("1.79575")
        if mode == "echo" and s == 50000:
            assert F("0.0004137") < loss_l <= loss_u < F("0.0004598")
        if not s:
            assert low[0] == low[1]
            interval("  W centered",wbase*low[0],2*high[0])
            assert wbase*low[0] > F("1.795")
    print("all rational checks passed")

if __name__ == "__main__":
    housing()
    delta,noise,wbase = base()
    l,u = angle()
    settings(l,u,delta,noise,wbase)
