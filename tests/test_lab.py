import unittest
from src.lab import read, generate, flags, rank, ndcg
from src.features import distance, pair

H = read("data/hotels.json")
W = read("configs/weights.json")


class Lab(unittest.TestCase):
    def test_missing(self):
        self.assertIsNone(generate(H[2])["evidence"])

    def test_time(self):
        self.assertIn("15:00", generate(H[0])["answer"])

    def test_translation(self):
        self.assertEqual([bool(flags(s,t)) for s,t,_ in read("data/translations.json")],
                         [True,True,False,False])
        self.assertIn("placeholder", flags("{name}", "hotel"))

    def test_features(self):
        self.assertAlmostEqual(distance(H[0],H[2]), 0.1112, places=3)
        self.assertEqual(pair(H[0],H[0]), (1,1,1,1))

    def test_ranking(self):
        rows = rank(H[0],H,W)
        self.assertEqual({x[0] for x in rows}, set("BCDF"))
        self.assertEqual(rank(H[0],H,[1,0,0,0])[0][0], "C")
        self.assertEqual(rank(H[4],H,W), [])

    def test_metric(self):
        labels = {"B":3,"C":0}
        self.assertEqual(ndcg(["B","C"],labels),1)
        self.assertLess(ndcg(["C","B"],labels),1)
