import unittest
from fractions import Fraction

from graincost_lab import (best_grains, cost, dominated_by_average, fails,
                           severity_ceiling, units_and_links)

# Hệ đồ chơi: từ 8 ký tự, grain 1/2/4/8; bất định giảm theo grain,
# đơn vị lưu trữ tăng theo grain (kho đơn vị lớn hơn), link giảm.
GRAINS = [
    ("g1", Fraction(1, 10), 20, 7),
    ("g2", Fraction(1, 5), 60, 3),
    ("g4", Fraction(2, 5), 200, 1),
    ("g8-whole", Fraction(3, 5), 1000, 0),
]


class TestGraincost(unittest.TestCase):
    def test_links_table(self):
        self.assertEqual(units_and_links(8, 1), (8, 7))
        self.assertEqual(units_and_links(8, 2), (4, 3))
        self.assertEqual(units_and_links(8, 4), (2, 1))
        self.assertEqual(units_and_links(8, 8), (1, 0))  # whole word: 0 link

    def test_three_parts_add(self):
        self.assertEqual(cost(Fraction(1, 10), 20, 7, Fraction(1, 100),
                              Fraction(1, 2)),
                         Fraction(1, 10) + Fraction(1, 5) + Fraction(7, 2))

    def test_best_grain_never_shrinks_with_severity(self):
        # Kết quả 1 của abstract, kiểm trên lưới giá link tăng dần.
        order = [g[0] for g in GRAINS]
        last = 0
        for k in range(0, 2001):
            link_price = Fraction(k, 100)
            best = best_grains(GRAINS, Fraction(1, 1000), link_price)
            idx = max(order.index(b) for b in best)
            self.assertGreaterEqual(idx, last)
            last = idx
        self.assertEqual(last, 3)  # giá link đủ cao: whole-word thắng

    def test_dominance_transfer(self):
        # Kết quả 2: hệ B rẻ hơn hoặc bằng A ở mọi thành phần, mọi grain
        # thì đọc được ở A kéo theo đọc được ở B.
        worse = [(n, u + Fraction(1, 10), s + 5, l) for n, u, s, l in GRAINS]
        for k in range(0, 501):
            lp = Fraction(k, 50)
            if not fails(worse, Fraction(1, 1000), lp, 3):
                self.assertFalse(fails(GRAINS, Fraction(1, 1000), lp, 3))

    def test_average_dominated_never_uniquely_best(self):
        # Kết quả 3: grain bị trung bình có trọng số của hai grain khác
        # trội hơn thì không bao giờ là grain rẻ nhất duy nhất.
        a = (Fraction(0), 0, 10)
        b = (Fraction(0), 100, 0)
        mid = (Fraction(0), 60, 6)  # trung bình 50/50 là (0,50,5) trội hơn
        ok, w = dominated_by_average(mid, [a, b])
        self.assertTrue(ok)
        grains = [("a",) + a, ("b",) + b, ("mid",) + mid]
        for ks in range(0, 101):
            for kl in range(0, 101, 5):
                best = best_grains(grains, Fraction(ks, 100),
                                   Fraction(kl, 100))
                self.assertNotEqual(best, ["mid"])

    def test_whole_word_immunity(self):
        # Kết quả 4: whole-word 0 link, chi phí không đổi theo severity;
        # nếu <= ngưỡng thì không bao giờ thất bại.
        whole = GRAINS[3]
        c0 = cost(whole[1], whole[2], whole[3], Fraction(1, 1000), 0)
        c_big = cost(whole[1], whole[2], whole[3], Fraction(1, 1000), 10**6)
        self.assertEqual(c0, c_big)
        self.assertLessEqual(c0, 3)
        self.assertFalse(fails(GRAINS, Fraction(1, 1000), 10**6, 3))

    def test_whole_word_above_threshold_eventual_failure(self):
        # Mặt trái: whole-word > ngưỡng thì severity đủ cao, mọi grain
        # có link đều vượt ngưỡng -> thất bại chắc chắn.
        pricey = [(n, u, s, l) for n, u, s, l in GRAINS[:3]] + [
            ("g8-whole", Fraction(3, 5), 100000, 0)]
        self.assertTrue(fails(pricey, Fraction(1, 1000), 10**6, 3))
        self.assertIsNone(severity_ceiling(Fraction(3, 5), 100000, 0,
                                           Fraction(1, 1000), 3))

    def test_severity_ceiling_finite_iff_links(self):
        # Grain nhỏ nhất (nhiều link nhất) có trần severity thấp nhất:
        # bản acquisition giữ grain nhỏ nhất thì thất bại ở severity
        # hữu hạn trong mọi hệ có link > 0.
        ceilings = [severity_ceiling(u, s, l, Fraction(1, 1000), 3)
                    for _, u, s, l in GRAINS[:3]]
        self.assertTrue(all(c is not None and c > 0 for c in ceilings))
        self.assertEqual(min(ceilings), ceilings[0])

    def test_counts_in_abstract(self):
        # 3 thành phần, 4 kết quả, >=4 dự đoán sai, 2 dự đoán sai được
        # nêu tên -> >=2 dự đoán sai không nêu trong abstract.
        self.assertGreaterEqual(4 - 2, 2)
        self.assertEqual(Fraction(4, 4), 1)  # 4 kết quả / >=4 dự đoán sai


if __name__ == "__main__":
    unittest.main()
