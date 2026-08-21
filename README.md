<div align="center">

# 🤖 AI 味扫描器 · ai-flavor-scanner

**一段中文，一秒 judge 出「AI 写的还是人写的」**

零依赖 · 纯 Python · 离线可用 · 支持 CLI / Python API / 美化建议

[![python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://python.org)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

</div>

---

## 为什么做这个

刷到太多「一眼 AI」的中文内容了：

> *随着人工智能的不断发展，我们正处于一个瞬息万变的时代。综上所述，AI 技术不仅赋能了各行各业……*

这种「AI 味」不是语法错误，而是**特征性的陈词、句式、结构痕迹**。ai-flavor-scanner 把这些痕迹量化成可解释的评分报告——帮你判断一篇文章是 AI 生成、混写，还是纯人工。

适合：
- 🧑‍🏫 老师/编辑 **审稿**，识别学生/作者是否 AI 代笔
- ✍️ 内容创作者 **自查**，避免发出去一股 AI 味
- 🔍 任何人 **好奇** 一段文本的 AI 痕迹浓度

## 快速开始

```bash
pip install ai-flavor-scanner

# CLI 用法
ai-flavor report.md            # 检测并输出报告
ai-flavor report.md --beautify  # 检测 + 美化建议
ai-flavor report.md --json      # JSON 输出
```

### 作为 Python 库

```python
from ai_flavor_detector import detect

r = detect("你的中文文本")
print(r.score)        # 0-100 加权分
print(r.flavor_level) # 强烈/明显/轻微/无 AI 味
print(r.report())     # 完整报告
print(r.to_dict())    # JSON 友好
```

## 特性

- **9 类特征**：AI 套话/二元对比/排比/抽象名词/情感过满/万能连接词/结尾金句/机械段落/括号补充
- **加权评分**：每类命中带权重，总分 0-100 可解释
- **美化建议**：命中项给出更自然的人工替换建议（`--beautify`）
- **零依赖**：纯 `re`，Python 3.8+ 直接跑
- **离线**：不调 API，不留数据
- **可嵌入**：`detect()` 函数即用，适合流水线/编辑器插件

## 示例

输入（典型 AI 文案）→ 输出报告：

```
AI 味检测报告
评分: 21.0/100  (明显 AI 味)
命中: 12 处

  [AI 套话/陈词] +2  总而言之
  [AI 套话/陈词] +2  综上所述
  [结尾金句]     +2  让我们拭目以待
  ...
```

## 路线图

- [x] v0.1 核心检测引擎（9 类特征）
- [x] v0.2 美化模式（命中项的高质量人工替换建议）
- [ ] v0.3 中文/英文双语支持
- [ ] v0.4 VS Code / Obsidian 插件
- [ ] v0.5 在线 demo 页（wasm）

## 工作原理

规则引擎：预置特征库（词表 + 正则）在文本中做模式匹配，统计命中并按权重累计评分。**不发请求、不存文本**，纯本地。

> ⚠️ 局限：规则不可能 100% 准确。高明的人类模仿或冷门文风可能漏报，AI 写得很「人」也可能低分。把它当**指标**，不当**判决**。

## License

MIT