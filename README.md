<div align="center">

# 🤖 ai-flavor-scanner · 中文 AI 味检测器

**一段中文，一秒 judge 出「AI 写的还是人写的」**

零依赖 · 纯 Python · 离线 · 可解释 · 带美化建议

[![python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://python.org)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/yvichyi/ai-flavor-scanner?style=social)](https://github.com/yvichyi/ai-flavor-scanner)

</div>

---

## 它能做什么

把一段中文文本放进去,它告诉你：

- **AI 味评分** 0–100,附带等级(强烈/明显/轻微/无)
- **命中详情** 哪句话、哪个词有 AI 味
- **风格画像** 套话密度、金句密度、抽象度、改进建议
- **美化建议** 自动替换 AI 味表达为更自然的人话

## 快速开始

```bash
pip install ai-flavor-scanner
```

```bash
# 检测文件
ai-flavor article.md

# 检测 + 美化建议
ai-flavor article.md --beautify

# 风格画像
ai-flavor article.md --profile

# JSON 输出
ai-flavor article.md --json
```

### Python 库

```python
from ai_flavor_detector import detect

r = detect("随着人工智能的不断发展……")
print(r.score, r.flavor_level)
print(r.report())
```

## 9 类检测特征

| 特征 | 示例 |
|------|------|
| AI 套话 | 总而言之、众所周知、赋能 |
| 二元对比 | 不是……而是…… |
| 排比痕迹 | 无论是……还是……都 |
| 抽象名词堆砌 | 价值、意义、内涵、格局 |
| 情感过满 | 无比、深深、由衷 |
| 万能连接词 | 与此同时、值得注意的是 |
| 结尾金句 | 让我们拭目以待、未来可期 |
| 机械段落开头 | 首先、其次、最后 |
| 括号补充 | 即……、也可以理解为…… |

## v0.3 新增:风格画像

```
📊 风格画像
  篇幅: 207 字 / 7 句
  AI 评分: 21.0/100 (明显 AI 味)
  
  套话密度: 33.8/千字  (正常 < 5)
  金句密度: 28.6%  (结尾升华倾向)
  
💡 改进建议:
  - 套话过多,建议删掉「总而言之/众所周知」类填充词
  - 结尾金句偏多,试试用具体事实收尾
```

## 在线体验

[打开浏览器 Demo →](https://github.com/yvichyi/ai-flavor-scanner/blob/main/examples/demo.html)
纯前端,不联网,粘贴即用。

## 工作原理

规则引擎 + 加权评分。**不发请求、不存文本、纯本地。**

> ⚠️ 局限：规则不是 100% 准确的。高明的人类模仿或冷门文风可能漏报。把它当**指标**,不当**判决**。

## License

MIT