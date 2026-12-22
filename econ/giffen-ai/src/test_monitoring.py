"""Hypothetical economics only; not a clinical monitoring prescription."""
import math
import unittest


class MonitoringCandidateTests(unittest.TestCase):
    def test_global_giffen_reversal_without_forced_monitoring(self):
        F, s, C, M, A, v = 120, 60, 60, 100, 1, 1.1
        for p, expected_n, expected_x in [(.25, 1, 60), (.35, 0, 120)]:
            candidates = []
            for n in range(3):
                B = M-C*n
                if B <= 0:
                    continue
                x = min(max(F-s*n, 0), max(B/p-1/A, 0))
                z = B-p*x
                value = A*min(x+s*n, F)+v*n+math.log(z)
                for i in range(20000):
                    t = i*B/p/20000
                    grid_value = A*min(t+s*n, F)+v*n+math.log(B-p*t)
                    self.assertGreaterEqual(value+1e-9, grid_value)
                candidates.append((value, n, x, z))
            _, n, x, z = max(candidates)
            self.assertEqual(n, expected_n)
            self.assertEqual(x, expected_x)
            self.assertAlmostEqual(p*x+C*n+z, M)

    def test_upgrade_relative_utility_derivative(self):
        F, s, C, M, v = 120, 60, 60, 100, 1.1
        p, h = .25, 1e-6
        relative = lambda q: v+math.log((M-C-q*(F-s))/(M-q*F))
        numerical = (relative(p+h)-relative(p-h))/(2*h)
        exact = (s*M-F*C)/((M-p*F)*(M-C-p*(F-s)))
        self.assertAlmostEqual(numerical, exact, places=7)
        self.assertGreater(relative(.25), 0)
        self.assertLess(relative(.35), 0)


if __name__ == '__main__':
    unittest.main()
