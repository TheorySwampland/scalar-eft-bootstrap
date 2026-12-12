"""Exact arithmetic for the finite identities in the article. No proof assistant is run."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, permutations
from math import comb, factorial, prod
from pathlib import Path


def require(value, description):
    if not value:
        raise ArithmeticError(description)


def bounds():
    c = [Q(1), Q(8), Q(16)]
    for n in range(3, 8):
        lower = sum(comb(n + 2 - a, n - a) * c[a] for a in range(n))
        other = c[2] + sum(comb(n + 2 - a, 2 - a) * c[a] for a in range(3))
        c.append((lower + other) / 2)
    require(c[3:] == [90, 274, 882, 2871, Q(18723, 2)], "angular bounds")
    grid = {(r, n): c[n] + sum(comb(r + n - a, n - a) * c[a] for a in range(n + 1))
            for r in range(2, 8) for n in range(2, 8)}
    bound = max(grid.values())
    require(bound == grid[7, 7] == 165855, "array bound")
    norm = bound * 32 * 6 * 8 * 3 * 4 * 5
    K, h = 10**11, 112
    epsilon, D = Q(5, 7)**h, Q(9, 7)**h
    require(norm == 15285196800 < K * Q(2, 5), "coefficient bound")
    require(epsilon < Q(1, 10**16) and 336*K*epsilon < Q(28, 2187), "gap")
    require(epsilon * Q(3, 5)**h == Q(3, 7)**h == D * Q(1, 3)**h, "crossover")
    require(Q(32, 3)*3*4*60*bound == 1273766400 < K*Q(2, 5), "degree-twelve bound")
    require((4480+336*2187*K)*epsilon < 28, "degree-twelve gap")
    print("Mixed moment bounds and explicit parameters OK")


@lru_cache(None)
def pole(i, position, r, n):
    """Coefficient of s^r u^n in 1/(i-position), with t=-s-u."""
    k = r + n
    factor = {"s": int(n == 0), "u": int(r == 0), "t": (-1)**k * comb(k, r)}
    return Q(factor[position], i**(k+1))


def matrix_unit(i, m):
    """Sum six channel pairs, halving the diagonal. One off-diagonal unit is symmetric."""
    @lru_cache(None)
    def at(r, n):
        return sum(pole(i, v, a, b) * pole(m, w, r-a, n-b)
                   for v, w in permutations("stu", 2)
                   for a in range(r+1) for b in range(n+1)) / (2 if i == m else 1)
    return at


def row_formula(i, m, r, n):
    """Independent partial fraction expansion of the same matrix unit."""
    rows = [(i, m)] if i == m else [(i, m), (m, i)]
    return sum((Q(1, b**(a+1)) + Q((-1)**a, (i+m)**(a+1)))
               * (pole(y, "s", r, n-a) + pole(y, "t", r, n-a))
               for y, b in rows for a in range(n+1))


def multiply_polynomial(left, right):
    coefficients = [0]*(len(left)+len(right)-1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            coefficients[i+j] += a*b
    return coefficients


def tests(at):
    def shift(row, i):
        @lru_cache(None)
        def shifted(r, n):
            return i*row(r, n) + row(r-1, n) + row(r, n-1)
        return shifted
    f = at
    for i in (1, 2, 3):
        f = shift(f, i)

    def heavy(n):
        return f(5, n) - 3*f(6, n) + 2*f(7, n)

    def forward(polynomial):
        square = multiply_polynomial(polynomial, polynomial)
        return sum(a*at(2*d+2, 0) for d, a in enumerate(square)) / 2
    psi = multiply_polynomial([-1, 4], [-1, 9])
    G = forward(multiply_polynomial([-1, 1], psi))
    B = forward(psi)
    W = -32*(heavy(5)-4*heavy(6)+3*heavy(7))
    # In degree twelve the endpoint factor only occurs once.
    G12 = sum(a*at(2*d+2, 0) for d, a in enumerate(
        multiply_polynomial([1, -1], multiply_polynomial(psi, psi)))) / 2
    W12 = -Q(32, 3)*(f(5, 5)-2*f(6, 5)-3*f(5, 6)+6*f(6, 6))
    return G, B, W, G12, W12


def three_mass():
    entries = 0
    for i, m in combinations_with_replacement((1, 2, 3), 2):
        at = matrix_unit(i, m)
        for k in range(2, 15):
            for q in range(k-1):
                require(at(k-q, q) == row_formula(i, m, k-q, q), ("row", i, m, k, q))
                entries += 1
        G, B, W, G12, W12 = tests(at)
        require(G12 == 0, ("degree-twelve defect", i, m))
        values = {(1, 1): -1280, (1, 2): -10, (1, 3): Q(4480, 2187), (2, 3): Q(28, 2187)}
        require(W12 == values.get((i, m), 0), ("degree-twelve test", i, m))
        require(G == 0, ("forward defect", i, m))
        require(W == (Q(28, 2187) if (i, m) == (2, 3) else 0), ("test", i, m))
        if i == 1:
            require(B == 576*(Q(1, m) + Q(1, m+1)), ("light", m))
        else:
            require(B == 0, ("no light", i, m))
    for i in (1, 2, 3):
        def scalar(r, n):
            return sum(pole(i, v, r, n) for v in "stu")
        require(tests(scalar) == (0, 576 if i == 1 else 0, 0, 0, 0), ("scalar", i))
    print(f"Six symmetric matrix units, {entries} dispersive entries and scalar removal OK")


def projection():
    """Expand the tests on the invariant basis by setting s=1, u=x."""
    coords = {}
    for m in range(8):
        for n in range(5):
            k = 2*m+3*n
            if not 2 <= k <= 14:
                continue
            poly = [1]
            for _ in range(m):
                poly = multiply_polynomial(poly, [2, 2, 2])
            for _ in range(n):
                poly = multiply_polynomial(poly, [0, -1, -1])
            def at(r, q):
                return Q(poly[q]) if r+q == k and q < len(poly) else Q(0)
            _, B, _, G12, W12 = tests(at)
            if k > 12:
                require(B == G12 == W12 == 0, ("projection", m, n))
            else:
                coords[m, n] = (W12, B, G12)
    require(len(coords) == 18 and coords[0, 4] == (-2304, 0, 0), "quartic in stu")
    table = ["| $k$ | $(m,n)$ | $W_{12}$ | $B$ | $G_{12}$ |",
             "| ---: | ---: | ---: | ---: | ---: |"]
    for (m, n), (w, b, g) in sorted(coords.items(), key=lambda item: (2*item[0][0]+3*item[0][1], item[0][1])):
        table.append(f"| {2*m+3*n} | $({m},{n})$ | {w} | {b} | {g} |")
    return "\n".join(table)


def rising(x, n):
    return prod((x+i for i in range(n)), start=Q(1))


def weight(L, K, n, m):
    a = n+m-K
    if a < 0:
        return Q(0)
    h, tau = (1+3*L)/2, 3*L
    return ((K+1)**2 * factorial(K) / L
            * (rising(h, n+m) / (rising(h, n)*rising(h, m)))**2
            * rising(tau+K, n) * rising(tau+K, m) / rising(tau+K, n+m+1)
            * Q((-1)**a, factorial(a)*factorial(K-n)*factorial(K-m)))


def shao_vichi(N, k, ell):
    if k+ell < N+1:
        return Q(0)
    f = factorial
    return Q((-1)**(k+N-ell+1)*f(N+k)*f(N+ell)*f(k+ell-1)**2,
             f(k)**2*f(ell)**2*f(N-k)*f(N-ell)*f(k+ell-N-1)*f(N+k+ell))


def tower():
    cases = 0
    for L in (Q(1, 3), Q(1), Q(2), Q(5, 2)):
        tau, h = 3*L, (1+3*L)/2
        for K in range(7):
            for n in range(K+1):
                coeff = [weight(L, K, n, m) for m in range(K+1)]
                if L == 1:
                    for m, c in enumerate(coeff):
                        require(c == Q(K+1, K+2)*shao_vichi(K+1, n+1, m+1), ("unit spacing", K, n, m))
                for u in (Q(-1, 4), Q(0), Q(1, 2)):
                    xi = L*(1-u)
                    R = (rising(h-xi, n)/rising(h, n))**2
                    E = ((K+1)**2 * rising(tau+K, n) * factorial(K)
                         / (factorial(K-n)*rising(xi+K-n, n+1)*rising(tau+K-xi, n+1)))
                    paired = sum(c*(1/(1+m/L-u)+1/(2+(n+m)/L+u)) for m, c in enumerate(coeff))
                    require(R*E == paired, ("cutoff", L, K, n, u))
                    cases += 1
    unit = shao_vichi(3, 2, 3)
    require([-shao_vichi(3, i, m)/unit for i, m in ((1, 3), (2, 2), (2, 3), (3, 3))]
            == [Q(1, 5), Q(3, 4), -1, Q(25, 27)], "three-level precedent")
    scalar = (3*Q(1, 3) + Q(1, 5)) / 16
    total = 2 + Q(1, 4) + Q(2, 27) + Q(1, 12)
    Z = total - Q(5, 3) - scalar
    require(total == Q(65, 27) and scalar == Q(3, 40), "second scalar")
    require(Z == Q(719, 1080) and 1/(3*Z) == Q(360, 719) > Q(1, 2), "near threshold")
    print(f"{cases} rational cutoff samples, unit-spacing comparison and weight bound OK")


if __name__ == "__main__":
    bounds()
    three_mass()
    table = projection()
    require(table in (Path(__file__).resolve().parents[1] / "mapping.md").read_text(), "Projection table")
    print("All 18 degree-twelve projection entries and g_(0,4) coefficient OK")
    tower()
