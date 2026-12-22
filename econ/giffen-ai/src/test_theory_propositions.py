"""Model-internal checks for JET_THEORY_DRAFT.md.

Run with: python3 -m unittest discover -s src -p 'test_*.py'

Every closed form here is compared against an independent brute-force
optimizer (grid search over the budget set) or a finite difference. These are
theoretical checks under fixed preferences; they are not empirical evidence.
"""
import math
import unittest


def brute_force_generator2(p, P, M, F, A, gamma, utility_w=math.log, n=240):
    """Grid-search max of A min(x+y,F) + gamma min(y,F) + W(z) s.t. px+Py+z<=M, z>0."""
    best_u, best = -math.inf, None
    for i in range(n + 1):
        x = (M / p) * i / n
        ymax = (M - p * x) / P
        for j in range(n + 1):
            y = ymax * j / n
            z = M - p * x - P * y
            if z <= 1e-12:
                continue
            u = A * min(x + y, F) + gamma * min(y, F) + utility_w(z)
            if u > best_u:
                best_u, best = u, (x, y, z)
    return best


def generator2_interior(p, P, M, F, gamma):
    """Closed-form interior solution of Theorem 2 (log outside utility)."""
    d = P - p
    x = (P * F - M) / d + 1.0 / gamma
    y = (M - p * F) / d - 1.0 / gamma
    z = d / gamma
    return x, y, z


class Proposition2Tests(unittest.TestCase):
    """Generator II with log outside utility: closed form vs brute force."""

    P, F, A, GAMMA = 2.0, 40.0, 1.0, 0.2

    def test_interior_closed_form_matches_brute_force(self):
        cases = [(1.0, 65.0), (1.2, 65.0), (0.8, 65.0),
                 (1.0, 82.0), (1.4, 82.0), (1.2, 70.0)]
        for p, M in cases:
            d = self.P - p
            # Interior regime: pF + d/gamma < M < PF + d/gamma, and A d > gamma p.
            self.assertLess(p * self.F + d / self.GAMMA, M)
            self.assertLess(M, self.P * self.F + d / self.GAMMA)
            self.assertGreater(self.A * d, self.GAMMA * p)
            x_cf, y_cf, _ = generator2_interior(p, self.P, M, self.F, self.GAMMA)
            x_bf, y_bf, _ = brute_force_generator2(p, self.P, M, self.F, self.A, self.GAMMA)
            self.assertAlmostEqual(x_bf, x_cf, delta=0.6, msg=f"x at p={p}, M={M}")
            self.assertAlmostEqual(y_bf, y_cf, delta=0.6, msg=f"y at p={p}, M={M}")

    def test_slope_sign_is_sign_of_PF_minus_M(self):
        # d x*/dp = (PF - M)/(P-p)^2 inside the interior band.
        # Giffen (positive slope) iff M < PF; normal (negative) iff M > PF.
        p, h = 1.0, 1e-6
        for M in [50.0, 65.0, 78.0]:  # below PF = 80: Giffen band
            x_hi = generator2_interior(p + h, self.P, M, self.F, self.GAMMA)[0]
            x_lo = generator2_interior(p - h, self.P, M, self.F, self.GAMMA)[0]
            slope = (x_hi - x_lo) / (2 * h)
            self.assertGreater(slope, 0.0)
            self.assertAlmostEqual(slope, (self.P * self.F - M) / (self.P - p) ** 2, places=4)
        for M in [82.0, 84.0]:  # above PF = 80: normal mixer
            x_hi = generator2_interior(p + h, self.P, M, self.F, self.GAMMA)[0]
            x_lo = generator2_interior(p - h, self.P, M, self.F, self.GAMMA)[0]
            self.assertLess((x_hi - x_lo) / (2 * h), 0.0)

    def test_no_amenity_gives_no_positive_slope(self):
        # Proposition 2(c): gamma = 0 means the premium good is never bought
        # for its amenity, so bus demand cannot rise with its own price.
        x_low = brute_force_generator2(1.0, self.P, 65.0, self.F, self.A, 0.0, n=120)[0]
        x_high = brute_force_generator2(1.2, self.P, 65.0, self.F, self.A, 0.0, n=120)[0]
        self.assertLessEqual(x_high, x_low + 0.6)


class GeneralConcaveWealthTests(unittest.TestCase):
    """Proposition 3: general concave W. Checked with W(z) = 2 sqrt(z)."""

    P, F, GAMMA, A = 4.0, 40.0, 2.0, 1.0

    @staticmethod
    def W1(z):
        return 1.0 / math.sqrt(z)  # W'(z)

    @staticmethod
    def W2(z):
        return -0.5 * z ** -1.5  # W''(z)

    def interior(self, p, M):
        d = self.P - p
        z = (d / self.GAMMA) ** 2  # FOC: W'(z) = gamma / d
        y = (M - p * self.F - z) / d
        return self.F - y, y, z

    def test_slope_formula_matches_finite_difference(self):
        p, h = 1.0, 1e-6
        for M in [60.0, 158.0]:
            x0, _, z0 = self.interior(p, M)
            d = self.P - p
            formula = x0 / d + self.W1(z0) / (d * d * self.W2(z0))
            fd = (self.interior(p + h, M)[0] - self.interior(p - h, M)[0]) / (2 * h)
            self.assertAlmostEqual(fd, formula, places=4)

    def test_giffen_iff_r_d_x_exceeds_z(self):
        # r(z) = -z W''/W' = 1/2 for W = 2 sqrt(z).
        p = 1.0
        d = self.P - p
        for M, expect_giffen in [(60.0, True), (158.0, False)]:
            x0, _, z0 = self.interior(p, M)
            r = -z0 * self.W2(z0) / self.W1(z0)
            self.assertAlmostEqual(r, 0.5)
            self.assertEqual(r * d * x0 > z0, expect_giffen)
            slope = x0 / d + self.W1(z0) / (d * d * self.W2(z0))
            self.assertEqual(slope > 0, expect_giffen)

    def test_brute_force_agrees_on_giffen_case(self):
        x_cf, _, _ = self.interior(1.0, 60.0)
        x_bf, _, _ = brute_force_generator2(
            1.0, self.P, 60.0, self.F, self.A, self.GAMMA,
            utility_w=lambda z: 2.0 * math.sqrt(z), n=240)
        self.assertAlmostEqual(x_bf, x_cf, delta=0.6)


class Proposition4AdoptionCliffTests(unittest.TestCase):
    """Generator III: sign of the upgrade's relative utility slope and the cliff price."""

    F, C, S, V = 10.0, 3.0, 2.0, 0.5

    def delta_u(self, p, M):
        z1 = M - self.C - p * (self.F - self.S)
        z0 = M - p * self.F
        return self.V + math.log(z1 / z0)

    def test_derivative_closed_form(self):
        h = 1e-6
        for M in [12.0, 20.0]:
            p = 1.0
            fd = (self.delta_u(p + h, M) - self.delta_u(p - h, M)) / (2 * h)
            closed = (self.S * M - self.F * self.C) / (
                (M - p * self.F) * (M - self.C - p * (self.F - self.S)))
            self.assertAlmostEqual(fd, closed, places=5)

    def test_sign_iff_M_below_FC_over_s(self):
        threshold = self.F * self.C / self.S  # = 15
        self.assertLess(12.0, threshold)
        self.assertGreater(20.0, threshold)
        # Use prices where both residual-cash terms stay positive (feasible region).
        self.assertLess(self.delta_u(0.9, 12.0) - self.delta_u(0.5, 12.0), 0.0)
        self.assertGreater(self.delta_u(0.9, 20.0) - self.delta_u(0.5, 20.0), 0.0)

    def test_cliff_price_closed_form_zeroes_delta_u(self):
        M = 12.0
        e = math.exp(self.V)
        p_star = (M * (e - 1) - self.C * e) / (self.F * (e - 1) - self.S * e)
        self.assertAlmostEqual(self.delta_u(p_star, M), 0.0, places=10)


if __name__ == "__main__":
    unittest.main()
