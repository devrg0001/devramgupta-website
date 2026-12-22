"""Run with python3 -m unittest discover -s src -p 'test_*.py'."""
import json
import unittest
from pathlib import Path
from model_threshold import demand, utility

ROOT=Path(__file__).resolve().parents[1]


class DemandTests(unittest.TestCase):
    def test_illustrative_price_rise(self):
        x,y,_=demand(1,5,200)
        x2,y2,_=demand(1.25,5,200)
        self.assertAlmostEqual(x,75)
        self.assertAlmostEqual(y,25)
        self.assertAlmostEqual(x2,80)
        self.assertAlmostEqual(y2,20)
        self.assertAlmostEqual(1.25*x2+5*y2,200)

    def test_closed_form_matches_independent_vertex_search(self):
        # Concave piecewise-linear utility: maximum occurs at an axis,
        # budget endpoint, or the throughput-kink/budget intersection.
        for p in [0.5,1,1.25,2,3]:
            for M in [0,40,100,150,200,400,500,700]:
                P,K,c=5,100,0.05
                candidates=[(0,0),(M/p,0),(0,M/P)]
                if p*K<=M:
                    candidates.append((K,0))
                if P*K<=M:
                    candidates.append((0,K))
                if p*K<=M<=P*K:
                    yy=(M-p*K)/(P-p)
                    candidates.append((K-yy,yy))
                best=max(utility(a,b,K,c) for a,b in candidates)
                x,y,_=demand(p,P,M,K,c)
                self.assertAlmostEqual(utility(x,y,K,c),best,places=9)
                self.assertGreaterEqual(x,0)
                self.assertGreaterEqual(y,0)
                self.assertAlmostEqual(p*x+P*y,M)

    def test_income_inferiority_and_slutsky(self):
        p,P,M=1,5,200
        x,_,_=demand(p,P,M)
        h=1e-5
        dxdp=(demand(p+h,P,M)[0]-demand(p-h,P,M)[0])/(2*h)
        dxdM=(demand(p,P,M+h)[0]-demand(p,P,M-h)[0])/(2*h)
        self.assertGreater(dxdp,0)
        self.assertLess(dxdM,0)
        self.assertAlmostEqual(dxdp,-x*dxdM,places=6)
        # Compensation keeps the original utility/bundle on the same kink.
        compensated=demand(p+h,P,M+x*h)[0]
        self.assertAlmostEqual(compensated,x,places=9)

    def test_corner_and_homogeneity(self):
        self.assertLess(demand(1.1,5,60)[0],demand(1,5,60)[0])
        self.assertEqual(demand(1,5,600)[0],0)
        a=demand(1,5,200)
        b=demand(2,10,400)
        self.assertEqual(a,b)

    def test_user_tutoring_example_is_optimal_not_only_feasible(self):
        for p, expected in [(1.0, (40.0, 10.0)), (2.0, (50.0, 0.0))]:
            x,y,_=demand(p,6,100,K=50,c=0.05)
            self.assertAlmostEqual(x,expected[0])
            self.assertAlmostEqual(y,expected[1])
            # Exhaustive fine grid over all budget-feasible human quantities.
            chosen=utility(x,y,K=50,c=0.05)
            for i in range(1667):
                human=i/100
                ai=(100-6*human)/p
                if ai>=0:
                    self.assertGreaterEqual(chosen+1e-9,utility(ai,human,K=50,c=0.05))
        results=json.loads((ROOT/'output/results_model.json').read_text())
        self.assertEqual(results['user_tutoring_example']['ai_quantity_pct_change'],25.0)

    def test_parameter_validation(self):
        for args in [(0,5,200),(1,5,-1),(5,5,200)]:
            with self.assertRaises(ValueError):
                demand(*args)


class DataTests(unittest.TestCase):
    def test_rolling_views_not_daily_panel(self):
        quantities=[]
        for view in ['day','week','month']:
            data=json.loads((ROOT/f'data/raw/openrouter/models_{view}_tokens.json').read_text())['data']
            r=next(x for x in data if x['model_permaslug']=='deepseek/deepseek-v4.1-flash-20260910' and x['variant']=='standard')
            self.assertEqual(r['date'],'2026-10-06 00:00:00')
            quantities.append(r['total_prompt_tokens']+r['total_completion_tokens'])
        self.assertTrue(quantities[0]<quantities[1]<quantities[2])

    def test_final_results_are_finite_and_noncausal(self):
        results=json.loads((ROOT/'output/results.json').read_text())
        self.assertEqual(results['verdict'],'AI Giffen behavior not verified')
        self.assertEqual(results['deepseek_descriptive']['evidence_status'],
                         'uncontrolled_aggregate_association_not_price_effect')
        model=json.loads((ROOT/'output/results_model.json').read_text())
        self.assertAlmostEqual(model['slutsky_residual'],0)


if __name__=='__main__':
    unittest.main()
