#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ai_flavor_detector/detector.py — 中文 AI 味检测核心引擎

零依赖、纯 Python。通过特征规则库检测中文文本中的「AI 生成痕迹」。
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import List

__version__ = "0.3.0"

CLICHES = [
    "总而言之", "总的来说", "综上所述", "值得注意的是", "不难发现",
    "众所周知", "毋庸置疑", "由此可见", "换句话说", "换言之",
    "值得一提的是", "在这个瞬息万变的时代", "随着人工智能的不断发展",
    "随着科技的飞速发展", "在这个数字化时代", "在当今社会",
    "发挥着越来越重要的作用", "具有重要意义", "影响深远",
    "时代洪流", "历史车轮", "激荡", "赋能", "抓手", "闭环",
    "底层逻辑", "颗粒度", "组合拳", "矩阵", "维度", "生态",
    "破圈", "出圈", "痛点", "痒点", "爽点", "场景化",
    "数字化", "智能化", "多元化", "精细化", "可落地", "可执行",
    "全方位", "多角度", "深层次", "高质高效", "持续输出",
    "开启新篇章", "谱写新篇章", "注入新动力", "增添新活力",
]

BINARY_CONTRAST = [
    r"不是.*而是.*", r"并非.*而是.*", r"与其说.*不如说.*",
    r"重要的不是.*而是.*", r"真正的问题不是.*而是.*",
    r"这不仅仅.*更是.*", r"不是简单的.*而是深刻的.*",
]

PARALLELISM = [
    r"无论是.*还是.*都", r"既.*又.*既.*又", r"让.*让.*让", r"为了.*为了.*为了",
]

ABSTRACT_NOUNS = [
    "价值", "意义", "力量", "精神", "内涵", "底蕴", "精髓",
    "灵魂", "温度", "厚度", "高度", "深度", "广度", "维度",
    "格局", "境界", "情怀", "使命", "担当", "责任",
]

EMOTIONAL_ADJ = [
    "无比", "极其", "非常非常", "深深", "强烈地", "由衷地",
    "由衷", "发自内心", "由衷地感谢", "震撼人心", "感人至深",
    "催人泪下", "发人深省", "引人深思", "令人深思",
]

FILLER_LINKS = [
    "与此同时", "除此之外", "此外", "同时", "另外",
    "值得注意的是", "需要指出的是", "应该看到的是",
    "从某种程度上来说", "从某种意义上说", "某种程度上",
]

KICKER_ENDING = [
    "让我们拭目以待", "未来可期", "值得期待", "前景广阔",
    "充满希望", "迈向更加美好的明天", "书写更加辉煌的篇章",
    "星辰大海", "诗和远方", "山海", "征途",
]

MECHANICAL_OPENERS = [
    r"^第[一二三四五]步[:：]?", r"^(首先|其次|再次|最后|最终)[,，]?", r"^造成|^导致|^因此|^所以[,，]?",
]

PAREN_STUFF = [
    r"（即[^）]{2,20}）", r"(换句话说[^）]{0,20})", r"（也可以理解为[^）]{0,30}）",
]


@dataclass
class Hit:
    name: str
    weight: float
    detail: str
    position: int = 0


@dataclass
class DetectionResult:
    text: str
    hits: List[Hit] = field(default_factory=list)

    @property
    def score(self) -> float:
        return min(100.0, sum(h.weight for h in self.hits))

    @property
    def flavor_level(self) -> str:
        s = self.score
        if s >= 40: return "强烈 AI 味"
        if s >= 15: return "明显 AI 味"
        if s >= 5: return "轻微 AI 味"
        return "基本无 AI 味"

    def report(self) -> str:
        lines = [f"AI 味检测报告", f"评分: {self.score:.1f}/100  ({self.flavor_level})", f"命中: {len(self.hits)} 处", ""]
        for h in sorted(self.hits, key=lambda x: -x.weight):
            lines.append(f"  [{h.name}] +{h.weight:.0f}  {h.detail}")
        return "\n".join(lines)

    def to_dict(self) -> dict:
        return {"score": self.score, "level": self.flavor_level, "hits": [{"name": h.name, "weight": h.weight, "detail": h.detail} for h in self.hits]}


def _find_cliche(text, words, name, w):
    hits = []
    for word in words:
        for m in re.finditer(re.escape(word), text):
            hits.append(Hit(name=name, weight=w, detail=word, position=m.start()))
    return hits


def _find_regex(text, patterns, name, w):
    hits = []
    for p in patterns:
        for m in re.finditer(p, text):
            hits.append(Hit(name=name, weight=w, detail=m.group(0)[:30], position=m.start()))
    return hits


def detect(text: str) -> DetectionResult:
    if not text or not text.strip():
        return DetectionResult(text="")
    hits, seen = [], set()
    def add(h):
        key = (h.name, h.detail, h.position)
        if key not in seen:
            seen.add(key); hits.append(h)
    for h in _find_cliche(text, CLICHES, "AI 套话/陈词", 2.0): add(h)
    for h in _find_regex(text, BINARY_CONTRAST, "二元对比句式", 3.0): add(h)
    for h in _find_regex(text, PARALLELISM, "排比痕迹", 2.5): add(h)
    for h in _find_cliche(text, ABSTRACT_NOUNS, "抽象名词堆砌", 1.0): add(h)
    for h in _find_cliche(text, EMOTIONAL_ADJ, "情感过满", 1.5): add(h)
    for h in _find_cliche(text, FILLER_LINKS, "万能连接词", 1.5): add(h)
    for h in _find_cliche(text, KICKER_ENDING, "结尾金句", 2.0): add(h)
    for h in _find_regex(text, MECHANICAL_OPENERS, "机械段落开头", 1.5): add(h)
    for h in _find_regex(text, PAREN_STUFF, "括号补充", 1.0): add(h)
    return DetectionResult(text=text, hits=hits)


BEAUTIFY_SUGGESTIONS = {
    "总而言之": "直接说结论,别绕", "综上所述": "直接下结论即可",
    "值得注意的是": "删掉,或换成具体事实", "不难发现": "删掉,直接展示",
    "众所周知": "删掉,或用来源/数据支撑", "毋庸置疑": "删掉,用事实说话",
    "由此可见": "删掉,直接给推论", "换句话说": "删掉,直接说第二遍",
    "随着人工智能的不断发展": "换成具体时间/事件背景",
    "随着科技的飞速发展": "换成具体语境", "在这个瞬息万变的时代": "删掉,直接说事",
    "赋能": "换成具体动作:支持/提升/帮助", "抓手": "换成具体方法/手段",
    "让我们拭目以待": "删掉,或给出明确预期", "未来可期": "删掉,或给出具体规划",
    "开启新篇章": "换成具体成果", "谱写新篇章": "换成具体成果",
}


def beautify(text):
    out = text
    stats = []
    for word, suggestion in BEAUTIFY_SUGGESTIONS.items():
        if word in out:
            n = out.count(word)
            out = out.replace(word, f"[{word}→{suggestion.split('，')[0]}]")
            stats.append((word, n, suggestion))
    return out, stats


def beautify_report(text):
    out, stats = beautify(text)
    lines = ["AI 味美化建议", f"发现 {len(stats)} 类可优化的 AI 味表达:", ""]
    for word, n, suggestion in stats:
        lines.append(f"  「{word}」×{n} → {suggestion}")
    lines.append("")
    lines.append("替换后示例:")
    lines.append(out)
    return "\n".join(lines)


def style_profile(text: str) -> dict:
    """分析文本写作风格:套话率/金句密度/抽象度/机械度"""
    if not text or not text.strip():
        return {"length": 0}
    r = detect(text)
    cliche_hits = [h for h in r.hits if h.name in ("AI 套话/陈词", "结尾金句")]
    abstract_hits = [h for h in r.hits if h.name == "抽象名词堆砌"]
    mech_hits = [h for h in r.hits if h.name == "机械段落开头"]
    sentences = [s for s in re.split(r"[。！？!?]", text) if s.strip()]
    total_sent = max(1, len(sentences))
    return {
        "length": len(text.strip()),
        "sentences": total_sent,
        "cliche_rate": round(len(cliche_hits) / max(1, len(text.strip())) * 1000, 1),
        "kicker_density": round(sum(1 for h in r.hits if h.name == "结尾金句") / total_sent * 100, 1),
        "abstraction": round(len(abstract_hits) / total_sent * 100, 1),
        "mechanical_openers": len(mech_hits),
        "ai_score": round(r.score, 1),
        "level": r.flavor_level,
    }


def profile_report(text: str) -> str:
    p = style_profile(text)
    lines = [
        "📊 风格画像",
        f"  篇幅: {p['length']} 字 / {p['sentences']} 句",
        f"  AI 评分: {p['ai_score']}/100 ({p['level']})",
        "",
        f"  套话密度: {p['cliche_rate']}/千字  (正常 < 5)",
        f"  金句密度: {p['kicker_density']}%  (结尾升华倾向)",
        f"  抽象度: {p['abstraction']}%  (抽象名词占句比)",
        f"  机械开头: {p['mechanical_openers']} 处  (段落模式化)",
        "",
    ]
    tips = []
    if p["cliche_rate"] >= 10: tips.append("套话过多,建议删掉「总而言之/众所周知」类填充词")
    if p["kicker_density"] >= 20: tips.append("结尾金句偏多,试试用具体事实收尾")
    if p["abstraction"] >= 30: tips.append("抽象名词偏多,换成具体数字/例子更有力")
    if p["mechanical_openers"] >= 3: tips.append("段落开头模式化,变化一下「首先/其次/最后」")
    if tips:
        lines.append("💡 改进建议:")
        for t in tips:
            lines.append(f"  - {t}")
    return "\n".join(lines)


def main():
    import sys
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__); sys.exit(0)
    if args[0] in ("-v", "--version"):
        print(f"ai-flavor-scanner {__version__}"); sys.exit(0)
    beautify_mode = "--beautify" in args or "-b" in args
    profile_mode = "--profile" in args
    json_mode = "--json" in args
    for path in args:
        if path.startswith("-"): continue
        try:
            with open(path, encoding="utf-8") as f:
                text = f.read()
        except Exception as e:
            print(f"⚠️ 读取失败 {path}: {e}", file=sys.stderr); continue
        if profile_mode:
            print(f"📄 {path}"); print(profile_report(text)); print(); continue
        if beautify_mode:
            print(f"📄 {path}"); print(beautify_report(text)); print(); continue
        r = detect(text)
        if json_mode:
            import json; print(json.dumps(r.to_dict(), ensure_ascii=False, indent=2)); continue
        print(f"📄 {path}"); print(r.report()); print()


if __name__ == "__main__":
    main()