import csv
import hashlib
import json
import math
import unittest
from pathlib import Path

import numpy as np
from commute import hard_demand, soft_demand, utility
from audit_commute_data import audit

ROOT = Path(__file__).resolve().parents[1]


class CommuteTests(unittest.TestCase):
    def test_full_consumption_example(self):
        self.assertEqual(hard_demand(1, 2, 65, 40, .2), (20, 20, 5))
        x, y, z = hard_demand(1.2, 2, 65, 40, .2)
        self.assertAlmostEqual(x, 23.75)
        self.assertAlmostEqual(y, 16.25)
        self.assertAlmostEqual(z, 4)
        self.assertAlmostEqual(1.2*x+2*y+z, 65)

    def test_global_solver_against_unrestricted_grid(self):
        # Grid includes missed attendance AND excess trips, with no assumed floor.
        # It is a lower bound, not an exact optimizer certificate; edge reduction
        # in soft_demand supplies the exact argument separately.
        for p in [.5, 1, 1.7]:
            for M in [8, 30, 65, 100]:
                for A in [.03, .2, 1]:
                    for gamma in [.05, .2, 2]:
                        P, F = 2, 40
                        x, y, z = soft_demand(p, P, M, F, gamma, A)
                        best = utility(x, y, z, F, gamma, A)
                        yy = np.linspace(0, M/P, 121)
                        for xx in np.linspace(0, M/p, 121):
                            zz = M-p*xx-P*yy
                            valid = zz > 0
                            values = (A*np.minimum(xx+yy[valid], F)
                                      + gamma*np.minimum(yy[valid], F)
                                      + np.log(zz[valid]))
                            if values.size:
                                self.assertGreaterEqual(best+1e-9, float(values.max()))
                        self.assertGreater(z, 0)
                        self.assertGreaterEqual(x, 0)
                        self.assertGreaterEqual(y, 0)
                        self.assertAlmostEqual(p*x+P*y+z, M)

    def test_soft_attendance_not_assumed(self):
        self.assertEqual(soft_demand(1, 2, 65, 40, .2, 1),
                         hard_demand(1, 2, 65, 40, .2))
        x, y, _ = soft_demand(1, 2, 65, 40, .2, .03)
        self.assertLess(x+y, 40)
        x, y, _ = soft_demand(1, 2, 8, 40, .2, 1)
        self.assertLess(x+y, 40)

    def test_sign_band_and_non_giffen_mixers(self):
        for M, sign in [(65, 1), (82, -1)]:
            before = hard_demand(1, 2, M, 40, .2)
            after = hard_demand(1.001, 2, M, 40, .2)
            self.assertTrue(0 < before[0] < 40)
            self.assertGreater(sign*(after[0]-before[0]), 0)
        self.assertEqual(hard_demand(1, 2, 44, 40, .2)[0], 40)
        self.assertEqual(hard_demand(1, 2, 90, 40, .2)[0], 0)
        # gamma*F<=1: no positive-slope mixture at M<PF.
        for M in [45, 65, 79]:
            self.assertEqual(hard_demand(1, 2, M, 40, .02)[0], 40)

    def test_slutsky_and_exact_hicks_compensation(self):
        p, P, M, F, gamma = 1, 2, 65, 40, .2
        x, y, z = hard_demand(p, P, M, F, gamma)
        h = 1e-5
        own = (hard_demand(p+h, P, M, F, gamma)[0]
               - hard_demand(p-h, P, M, F, gamma)[0])/(2*h)
        income = (hard_demand(p, P, M+h, F, gamma)[0]
                  - hard_demand(p, P, M-h, F, gamma)[0])/(2*h)
        compensated = -1/(gamma*(P-p))
        self.assertAlmostEqual(own, compensated-x*income, places=6)
        self.assertLess(compensated, 0)
        # Exact expenditure to preserve gamma*y+log(z) at the new fare.
        pn = p+h
        zn = (P-pn)/gamma
        yn = y+math.log(z/zn)/gamma
        xn = F-yn
        Mn = pn*xn+P*yn+zn
        actual = hard_demand(pn, P, Mn, F, gamma)
        self.assertAlmostEqual(actual[0], xn)
        self.assertAlmostEqual(gamma*actual[1]+math.log(actual[2]),
                               gamma*y+math.log(z))
        self.assertLess(actual[0], x)

    def test_finite_change_and_homogeneity(self):
        x = hard_demand(1, 2, 65, 40, .2)[0]
        xn = hard_demand(1.2, 2, 65, 40, .2)[0]
        self.assertAlmostEqual(xn/x-1, (1-1/(.2*x))*.2/(1-.2))
        # Scale the price of z as well; current interface normalizes it to 1.
        # Instead verify scaling trip units F,x,y and inverse gamma consistently.
        a = hard_demand(1, 2, 65, 40, .2)
        b = hard_demand(1, 2, 130, 80, .1)
        for aa, bb in zip(a, b):
            self.assertAlmostEqual(bb, 2*aa)

    def test_aggregate_audit_and_merger(self):
        rows, result = audit()
        self.assertEqual(len(rows), 72)
        self.assertEqual(result['source_rows'], 2734)
        self.assertEqual(result['status'], 'segment_giffen_not_identifiable_from_this_dataset')
        self.assertAlmostEqual(result['comparisons']['all_franchised_bus']['may_to_july_pct'],
                               -1.4572156342138598)
        with (ROOT/'data/raw/commute/hk_table21s.csv').open(encoding='utf-8-sig') as source:
            raw = list(csv.DictReader(source))
        combined = sum(float(r['AVG_DAILY_PAX']) for r in raw
                       if r['YR_MTH']=='202305' and r['TTD_PTO_CODE'] in ['CTB','NWFB'])
        actual = next(r for r in rows if r['month']==202305 and r['series']=='citybus_plus_nwfb')
        self.assertAlmostEqual(actual['average_daily_passenger_journeys_source_units'], combined)
        saved = json.loads((ROOT/'output/results_commute_data_audit.json').read_text())
        self.assertEqual(result, saved)

    def test_raw_source_hashes_and_formats(self):
        directory = ROOT/'data/raw/commute'
        manifest = json.loads((directory/'manifest.json').read_text())
        for entry in manifest:
            self.assertEqual(entry['status'], 'downloaded')
            payload = (directory/entry['file']).read_bytes()
            self.assertEqual(hashlib.sha256(payload).hexdigest(), entry['sha256'])
            if entry['file'].endswith('.pdf'):
                self.assertTrue(payload.startswith(b'%PDF-'))

    def test_validation_and_saved_artifacts(self):
        for args in [(0,2,65,40,.2),(2,2,65,40,.2),
                     (1,2,40,40,.2),(1,2,65,40,float('nan'))]:
            with self.assertRaises(ValueError):
                hard_demand(*args)
        results = json.loads((ROOT/'output/results_commute.json').read_text())
        self.assertEqual(results['status'], 'theory_verified_empirical_giffen_not_verified')
        self.assertAlmostEqual(results['bus_quantity_pct'], 18.75)


if __name__ == '__main__':
    unittest.main()
