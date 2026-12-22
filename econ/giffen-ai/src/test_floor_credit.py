"""Run with python3 -m unittest discover -s src -p 'test_*.py'."""
import unittest

from floor_credit import own_price_elasticity, required_principal


class GiffenLiabilityTests(unittest.TestCase):
    def test_principal_exact_formula(self):
        # G=40, L=10 -> residual 30; 30/0.85 is the gross principal needed to net 30.
        self.assertAlmostEqual(required_principal(40, 10, 0.15), 30 / 0.85)
        self.assertAlmostEqual(required_principal(40, 10, 0.20), 30 / 0.80)

    def test_positive_own_price_response_and_magnitude(self):
        q1 = required_principal(40, 10, 0.15)
        q2 = required_principal(40, 10, 0.20)
        self.assertGreater(q2, q1)  # upward-sloping: classic Giffen sign
        self.assertAlmostEqual(100 * (q2 / q1 - 1), 6.25)

    def test_zero_outside_rationed_region(self):
        # If the cheaper source covers the shortfall there is no expensive borrowing.
        self.assertEqual(required_principal(10, 10, 0.15), 0.0)
        self.assertEqual(required_principal(4, 10, 0.30), 0.0)

    def test_elasticity_is_f_over_one_minus_f(self):
        self.assertAlmostEqual(own_price_elasticity(0.15), 0.15 / 0.85)
        self.assertAlmostEqual(own_price_elasticity(0.23), 0.23 / 0.77)
        # Independent finite-difference check of the closed form.
        f, h = 0.15, 1e-6
        q_up, q_dn = required_principal(40, 10, f + h), required_principal(40, 10, f - h)
        num = ((q_up - q_dn) / (2 * h)) * f / required_principal(40, 10, f)
        self.assertAlmostEqual(num, own_price_elasticity(f), places=4)

    def test_rejects_infeasible_fee(self):
        for bad in [-0.01, 1.0, 1.5]:
            with self.assertRaises(ValueError):
                required_principal(40, 10, bad)
            with self.assertRaises(ValueError):
                own_price_elasticity(bad)

    def test_schedule_increases_monotonically(self):
        qs = [required_principal(40, 10, f) for f in (0.05, 0.1, 0.2, 0.35, 0.5)]
        self.assertEqual(qs, sorted(qs))


if __name__ == "__main__":
    unittest.main()
