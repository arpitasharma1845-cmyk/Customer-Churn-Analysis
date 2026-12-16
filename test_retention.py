import unittest
import pandas as pd
import numpy as np
import retention as r


class RetentionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(r.SOURCE).sort_values("customerID").reset_index(drop=True)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            r.validate(pd.concat([self.df, self.df.iloc[:1]]))

    def test_tenure(self):
        with self.assertRaises(ValueError):
            r.validate(self.df.assign(tenure=0))

    def test_snapshot(self):
        r.validate(self.df)
        table = r.segments(self.df)
        self.assertEqual((len(table), table.accounts.sum(), table.exits.sum()), (12, 7043, 1869))
        self.assertAlmostEqual(table.exit_charges.sum(), 139130.85)
        self.assertTrue((table.exits == 0).any())

    def test_disjoint(self):
        train, test = r.split(self.df.Churn.eq("Yes").to_numpy(int))
        self.assertEqual(len(set(train) & set(test)), 0)
        self.assertEqual(len(set(train) | set(test)), len(self.df))

    def test_leakage(self):
        fields = {"Churn", "RevenueAtRisk", "AnnualRevenueAtRisk", "customerID", "TotalCharges"}
        self.assertFalse(fields.intersection(r.FEATURES))
        metrics, results = r.evaluate(self.df.drop(columns=list(fields - {"Churn"})))
        self.assertEqual(metrics["test"], 1409)
        self.assertEqual(results[results.capacity == 20].exits.tolist(), [186, 139])

    def test_auc_ties(self):
        self.assertEqual(r.auc(np.array([0,1]), [0.5,0.5]), 0.5)
        self.assertEqual(r.auc(np.array([0,1]), [0.1,0.9]), 1.0)
