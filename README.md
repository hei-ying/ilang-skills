# I-Lang — AI 原生压缩协议

[English](./README.md) | [中文](./README_ZH.md)

<p align="center">
  <img src="https://img.shields.io/badge/token%20savings-40--65%25-green?style=flat-square" alt="Token Savings">
  <img src="https://img.shields.io/badge/compatible-Claude%20%7C%20Codex%20%7C%20OpenClaw-blue?style=flat-square" alt="Compatible Clients">
  <img src="https://img.shields.io/github/license/openclaw/ilang-skills?style=flat-square" alt="License">
</p>

将自然语言提示压缩为紧凑的结构化指令，节省 **40-65%** token。

## 特性

- 🚀 **Token 节省**: 40-65% token 减少
- 🔌 **多客户端支持**: Claude, Codex, OpenClaw, ChatGPT, Gemini
- 📦 **预定义模板**: 常用任务模板，开箱即用
- 🛠️ **CLI 工具**: 计算器、模板库
- 📚 **完整文档**: 语法参考、使用示例

## 安装

### OpenClaw

```bash
npx clawhub install ilang
```

### Claude / Codex

将 `SKILL.md` 内容添加到你的 Agent 配置中。

### 手动安装

```bash
git clone https://github.com/openclaw/ilang-skills.git ~/.openclaw/skills/ilang
```

## 快速开始

### 基本语法

```
[操作符:@目标|参数]=>[操作符|参数]=>[Ω]
```

### 示例对比

| 自然语言 | I-Lang | Token 节省 |
|----------|--------|------------|
| "提取这个网页的文本并转为 Markdown" | `[SCRP:@ISEE\|url=tgt]=>[FMT\|fmt=md]=>[Ω]` | 58% |
| "读取所有 .md 文件并合并" | `[LIST:@LOCAL\|mch="*.md"]=>[Π:READ]=>[Σ]=>[Ω]` | 65% |
| "总结为3个要点" | `[Σ:@PREV\|sty=bullets,len=3,ton=pro]` | 52% |

## 操作符

| 操作符 | 功能 |
|--------|------|
| `SCRP` | 网页抓取 |
| `LIST` | 文件列表 |
| `READ` | 读取内容 |
| `FMT` | 格式化 |
| `Σ` | 总结 |
| `Π` | 处理 |

## 使用示例

### OpenClaw

```
[LIST:@LOCAL|mch="*.py"]=>[Π:READ]=>[Σ|sty=bullets,len=5]=>[Ω]
```

### Claude API

```python
response = client.messages.create(
    model="claude-opus-4-6",
    messages=[{
        "role": "user", 
        "content": "[SCRP:@ISEE|url=https://example.com]=>[FMT|fmt=md]=>[Ω]"
    }]
)
```

## CLI 工具

### Token 计算器

```bash
python3 scripts/calculate_savings.py \
  --original "你的原始提示词" \
  --ilang "[LIST:@LOCAL|mch=\"*.md\"]=>[Π:READ]=>[Σ]=>[Ω]"
```

### 模板库

```bash
# 列出所有模板
python3 scripts/templates.py --list

# 按类别筛选
python3 scripts/templates.py --category web

# 搜索
python3 scripts/templates.py --search markdown
```

## 文档

- [完整语法参考](./SKILL.md)
- [操作符详解](./references/operators.md)
- [模板库](./references/templates.md)

## 兼容性

| 客户端 | 状态 | 说明 |
|--------|------|------|
| OpenClaw | ✅ 支持 | 完整支持 |
| Claude | ✅ 支持 | 通过 API |
| Codex | ✅ 支持 | 通过 API |
| ChatGPT | ✅ 支持 | 直接使用 |
| Gemini | ✅ 支持 | 直接使用 |

## 贡献

欢迎提交 Issue 和 PR！

## 许可证

MIT License

---

*基于 [I-Lang](https://ilang.ai) 协议开发*
