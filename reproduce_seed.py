"""Optional numerical reconstruction of the shooting seed from a coarse guess.

The proof only uses verify.py. No convergence assumption from this search
is used in any of its interval checks.
"""

from verify import M, R, apply, ctx, flow, residual, seed


def evaluate(w, degree):
    last = flow(w, 5, degree)[-1]
    z = apply(lambda p: p(1).mid(), last)
    return M([[a.mid()] for a in residual(*z, w)])


def main():
    ctx.dps = 65
    # Rounded estimates from the exploratory symmetric half-step solve.
    guess = """
    0.837122579024 0.386068957106 0.023741370579 0.000039074383
    0.000000000051 0 0 0
    0.903139688903 0.725871476263 0.637043961826 0.634912600328
    0.634911000496 0.634911000495 0.634911000495 0.634911000495 0.634911000495
    """
    w = list(map(R, guess.split()))
    delta = R("1e-20")
    initial = evaluate(w, 40)
    cols = []
    for j in range(len(w)):
        v = w.copy()
        v[j] += delta
        cols.append(((evaluate(v, 40) - initial) / delta).mid().entries())
    inverse = M(cols).transpose().inv().mid()
    ctx.dps = 130
    # Reuse this approximate inverse. Raise the Taylor order as needed.
    for degree in [30, 36, 44, 52, 62, 72, 82, 92, 100, 104]:
        r = evaluate(w, degree)
        print(
            "degree", degree, "residual", max(map(abs, r.entries())).str(5), flush=True
        )
        correction = (inverse * r).entries()
        w = [(a - b).mid() for a, b in zip(w, correction)]
    # Only now read the certificate for comparison.
    diff = max(abs(a - b) for a, b in zip(w, seed(), strict=True))
    print("Largest absolute discrepancy from seed.txt", diff.str(8))
    assert diff < R("1e-98")


if __name__ == "__main__":
    main()
