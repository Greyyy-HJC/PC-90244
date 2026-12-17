"""Finite interval checks for the proposed PC-90244 proof (see proof.md).

Uses real balls throughout. The seed is an arbitrary decimal input, not a
trusted numerical solution. All implications of the checks are in the text.
Run without -O so that inequalities are checked.
"""

from pathlib import Path

from flint import arb as R
from flint import arb_mat as M
from flint import arb_poly as P
from flint import ctx

if not __debug__:
    raise SystemExit("Rerun without -O")

K = 8
J = list(range(-K, K + 1))


def sign(j):
    return int(j < 0) - int(j > 0)


def start(w):
    return (
        {j: w[abs(j)] if abs(j) < K else R(0) for j in J},
        {j: sign(j) * w[K + abs(j) - 1] if j else R(0) for j in J},
    )


def rhs(x, y):
    u = {j: y[j] * x[j + 1] - x[j] * y[j + 1] for j in J[:-1]}

    def D(z, j):
        return (u[j] * z[j + 1] if j < K else 0) - (
            u[j - 1] * z[j - 1] if j > -K else 0
        )

    return ({j: D(x, j) if abs(j) < K else P([]) for j in J}, {j: D(y, j) for j in J})


def residual(x, y, w):
    return (
        [x[j] - x[-1 - j] for j in range(K)]
        + [y[j] + y[-1 - j] for j in range(1, K)]
        + [y[K] + w[-1], w[0] ** 2 + 2 * sum(a * a for a in w[1:K]) - 1]
    )


def apply(fn, z):
    return tuple({j: fn(q[j]) for j in J} for q in z)


def step(z, h, D):
    """Generate a polynomial on [0,1]. Later we check its full ODE defect."""
    s = apply(lambda a: P([a]), z)
    for n in range(1, D + 1):
        f = rhs(*s)
        s = tuple(
            {j: (q[j].truncate(n) * h).integral() + a[j] for j in J}
            for q, a in zip(f, z)
        )
    return s


def flow(w, N, D):
    z = start(w)
    h = R(1) / (2 * N)
    out = []
    for i in range(N):
        s = step(z, h, D)
        out.append(s)
        z = apply(lambda p: p(1).mid(), s)
    return out


def mag(p):
    return sum(map(abs, p.coeffs()), R(0))


def bounds(w, N, D, verbose=False):
    parts = flow(w, N, D)
    h = R(1) / (2 * N)
    a = start(w)
    defect = R(0)
    jump = R(0)
    peak = R(0)
    rim = R(0)
    for s in parts:
        f = rhs(*s)
        for q, d, init in zip(s, f, a):
            for j in J:
                jump = jump.max(abs(q[j][0] - init[j]))
                defect = defect.max(mag(q[j].derivative() - d[j] * h))
                peak = peak.max(
                    mag(q[j]) * (2 ** max(0, abs(j) - 4) if q is s[0] else 1)
                )
                if q is s[0] and abs(j) == K - 1:
                    rim = rim.max(mag(q[j]))
        a = apply(lambda p: p(1), s)
    residual0 = residual(*a, w)
    if verbose:
        print(
            "jump defect peak rim residual",
            *[float(z) for z in [jump, defect, peak, rim, max(map(abs, residual0))]],
            flush=True,
        )
    return residual0, parts, jump, defect, peak, rim


def test_cell(x, y):
    """Check (A1) and the auxiliary bounds on a closed time interval."""

    def cross(a, b, j):
        return a[j] * b[j + 1] - b[j] * a[j + 1]

    u = {j: cross(y, x, j) for j in range(-7, 7)}

    def D(z, j):
        return u[j] * z[j + 1] - u[j - 1] * z[j - 1]

    dx, dy = ({j: D(z, j) for j in range(-6, 7)} for z in (x, y))
    du = {j: cross(dy, x, j) + cross(y, dx, j) for j in range(-6, 6)}

    def D2(z, dz, j):
        return D(dz, j) + du[j] * z[j + 1] - du[j - 1] * z[j - 1]

    xx, yy = ({j: D2(z, dz, j) for j in range(-5, 6)} for z, dz in ((x, dx), (y, dy)))

    def ratio(i, j):
        a = x[i] / x[j]
        b = (dx[i] - a * dx[j]) / x[j]
        c = (xx[i] - a * xx[j] - 2 * b * dx[j]) / x[j]
        return a, b, c

    # v = j+t, either sign of t. On this half-step take the 3 cells in [-3.5,-.5].
    for j in [-3, -2, -1]:
        assert x[j] > 0 and u[j] > 0
        b = sum(x[i] * x[i] for i in range(-K, j + 1)) + R(0, "1e-78")
        db = 2 * u[j] * x[j] * x[j + 1]
        F = du[j] / u[j] + dx[j] / x[j] + dx[j + 1] / x[j + 1]
        # e(v) is the square root of k(b(v)).
        a, p, q = ratio(j - 1, j)
        e = y[j - 1] - a * y[j]
        de = dy[j - 1] - p * y[j] - a * dy[j]
        dde = yy[j - 1] - q * y[j] - 2 * p * dy[j] - a * yy[j]
        assert e > 0 and de > 0 and dde + de * (de / e + db / b - F) > 0, (
            "k",
            j,
            e,
            de,
            dde,
            F,
            db / b,
        )
        # h here is the capital H in the proof, the square root of h(b(v)).
        a, p, q = ratio(j + 2, j + 1)
        h = y[j + 1] * a - y[j + 2]
        dh = dy[j + 1] * a + y[j + 1] * p - dy[j + 2]
        ddh = yy[j + 1] * a + 2 * dy[j + 1] * p + y[j + 1] * q - yy[j + 2]
        assert h > 0 and dh < 0 and ddh - dh * (dh / h + F) > 0, ("h", j, h, dh, ddh, F)
        if j <= -2:
            d = dx[j] / x[j]
            dd = xx[j] / x[j] - d * d
            E = de / e
            dE = dde / e - E * E
            assert (
                d > 2 and abs(dd) < d * d / 2 and E > 0 and E < R(".05") and dE > 0
            ), ("bounds", j, d, dd, E, dE)
            assert x[j] < R(".14") and R(".63") < y[j] < R(".87")
            if j == -3:
                assert (
                    d > 6
                    and abs(dd) < d * d / 4
                    and d > R("1.7") * dx[j + 1] / x[j + 1]
                )
                assert x[j] < R(".002") and y[j] < R(".66")
    assert x[0] > 0
    for j in range(-K, -3):
        assert abs(x[j]) < R("2e-7") and R(".63") < y[j] < R(".64")
    for j in range(-K, -4):
        assert abs(x[j]) < R("1e-14")
    for j in range(-K, -5):
        assert abs(x[j]) < R("1e-29")


def check_shape(parts, n):
    ctx.dps = 50
    for i, s in enumerate(parts):
        for l in range(n):
            t = R(2 * l + 1, 1) / (2 * n)
            x, y = apply(lambda p, t=t: p(t) + R(0, "1e-43"), s)
            try:
                test_cell(x, y)
                test_cell({j: x[-j] for j in J}, {j: -y[-j] for j in J})
            except AssertionError:
                print("failed", i, l, t, flush=True)
                raise
    print("checked cells", 2 * n * len(parts))


def finite_map(w):
    r, _, jump, defect, peak, _ = bounds(w, 4, 38)
    assert jump < R("1e-37") and defect < R("1e-37") and peak < R(".95")
    return r


def seed():
    data = Path(__file__).with_name("seed.txt").read_text().split()
    assert len(data) == 2 * K + 1
    return list(map(R, data))


def check_jacobian():
    """See Appendix A2 for the finite-difference truncation and flow errors."""
    ctx.dps = 55
    w = seed()
    eps = R("1e-15")
    r = finite_map(w)
    cols = []
    for j in range(len(w)):
        v = w.copy()
        v[j] += eps
        cols.append([(a - b) / eps + R(0, "1e-8") for a, b in zip(finite_map(v), r)])
    inv = M(cols).transpose().inv()
    norm = R(0)
    for row in inv.tolist():
        norm = norm.max(sum(map(abs, row)))
    assert norm < 12
    print("Finite Jacobian inverse, row sum bound", norm.str(8), flush=True)


def main():
    ctx.dps = 110
    w = seed()
    assert R(".63") < w[-1] < R(".64")
    r, parts, jump, defect, peak, rim = bounds(w, 5, 94, True)
    assert jump < R("1e-95") and defect < R("1e-95") and peak < R(".95")
    assert rim < R("1e-65") and all(abs(z) < R("1e-95") for z in r)
    x, y = start(w)
    us = [y[j] * x[j + 1] - x[j] * y[j + 1] for j in J[:-1]]
    length = sum(u * u for u in us).sqrt() + R(0, "1e-47")
    assert R("1.13030701345699353125") < length < R("1.13030701345699353126")
    print("Length enclosure", length.str(32), flush=True)
    x, y = apply(lambda q: q(1) + R(0, "1e-43"), parts[-1])
    j = -4
    assert R("1e-7") < x[j] < R("2e-7")
    assert 13 < rhs(x, y)[0][j] / x[j] < 14
    check_jacobian()
    check_shape(parts, 512)
    print("PASS - all finite interval tests succeeded")


if __name__ == "__main__":
    main()
