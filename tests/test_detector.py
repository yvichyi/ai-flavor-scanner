#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ai_flavor_detector import detect

class TestDetector(unittest.TestCase):
    def test_ai_sample_high_score(self):
        text = ("随着人工智能的不断发展，我们正处于一个瞬息万变的时代。"
                "综上所述，AI 技术不仅赋能了各行各业，更重要的是，它开启了全新的篇章。"
                "总而言之，这不仅仅是一项技术革命，而是一场深刻的社会变革。"
                "让我们拭目以待，未来可期。")
        r = detect(text)
        self.assertGreaterEqual(r.score, 10)
        self.assertIn("AI 味", r.flavor_level)
        self.assertGreaterEqual(len(r.hits), 5)

    def test_normal_text_low_score(self):
        r = detect("今天下午去超市买了牛奶和鸡蛋，回来做了个蛋炒饭，味道不错。")
        self.assertLess(r.score, 5)
        self.assertEqual(r.flavor_level, "基本无 AI 味")

    def test_mixed_text(self):
        r = detect("写代码要关注可读性。值得注意的是，好的注释能让团队协作更顺畅。")
        self.assertLess(r.score, 15)

    def test_empty_text(self):
        r = detect("")
        self.assertEqual(r.score, 0)
        self.assertEqual(len(r.hits), 0)

    def test_report_format(self):
        r = detect("总而言之，让我们拭目以待。")
        self.assertIn("AI 味检测报告", r.report())

    def test_to_dict(self):
        d = detect("总而言之。").to_dict()
        self.assertIn("score", d); self.assertIn("level", d); self.assertIn("hits", d)

if __name__ == "__main__":
    unittest.main()
