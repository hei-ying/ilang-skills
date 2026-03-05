---
name: ilang
description: "I-Lang AI 原生压缩协议。使用场景：(1) 压缩长提示词以节省 token 成本，(2) 标准化重复任务指令，(3) 链式调用多个操作。典型节省 40-65% token。支持 Claude、Codex、OpenClaw 等所有支持 Skills 的 AI 客户端。"
metadata:
  author: OpenClaw Team
  homepage: https://ilang.ai
  tags: [compression, token-optimization, prompt-engineering]
---

# I-Lang — AI 原生压缩协议

将自然语言提示压缩为紧凑的结构化指令，节省 40-65% token。

## 快速开始

### 基本语法

```
[操作符:@目标|参数]=>[操作符|参数]=>[Ω]
```

| 符号 | 含义 |
|------|------|
| `[]` | 指令块 |
| `=>` | 管道/链式调用 |
| `@` | 引用来源 |
| `Ω` | 输出标记 |

### 示例对比

| 自然语言 | I-Lang | Token 节省 |
|----------|--------|------------|
| "提取这个网页的文本并转为 Markdown" | `[SCRP:@ISEE\|url=tgt]=>[FMT\|fmt=md]=>[Ω]` | 58% |
| "读取所有 .md 文件并合并" | `[LIST:@LOCAL\|mch="*.md"]=>[Π:READ]=>[Σ]=>[Ω]` | 65% |
| "总结为3个要点" | `[Σ:@PREV\|sty=bullets,len=3,ton=pro]` | 52% |

---

## 操作符参考

### 1. SCRP — 网页抓取

```bash
# 抓取网页内容
[SCRP:@ISEE|url=https://example.com]=>[Ω]

# 抓取并转 Markdown
[SCRP:@ISEE|url=https://example.com]=>[FMT|fmt=md]=>[Ω]

# 抓取并提取特定元素
[SCRP:@ISEE|url=https://example.com|sel=title]=>[Ω]
```

### 2. LIST — 文件列表

```bash
# 列出所有 .md 文件
[LIST:@LOCAL|mch="*.md"]=>[Ω]

# 列出特定目录
[LIST:@LOCAL|path=/docs]=>[Ω]

# 递归列出
[LIST:@LOCAL|path=/src|rec=true]=>[Ω]
```

### 3. READ — 读取内容

```bash
# 读取文件
[READ:@LOCAL|path=/readme.md]=>[Ω]

# 读取多个文件
[READ:@LOCAL|mch="*.md"]=>[Ω]
```

### 4. FMT — 格式化

```bash
# 转为 Markdown
[FMT:@PREV|fmt=md]=>[Ω]

# 转为 JSON
[FMT:@PREV|fmt=json]=>[Ω]

# 转为纯文本
[FMT:@PREV|fmt=txt]=>[Ω]
```

### 5. Σ (Sigma) — 总结

```bash
# 3 个要点
[Σ:@PREV|sty=bullets,len=3]=>[Ω]

# 专业风格
[Σ:@PREV|sty=bullets,len=3,ton=pro]=>[Ω]

# 简短摘要
[Σ:@PREV|sty=summary,len=50]=>[Ω]
```

### 6. Π (Pi) — 处理

```bash
# 合并内容
[Π:@PREV|op=merge]=>[Ω]

# 过滤内容
[Π:@PREV|op=filter|type=code]=>[Ω]

# 排序
[Π:@PREV|op=sort]=>[Ω]
```

---

## 预定义引用

| 引用 | 含义 |
|------|------|
| `@ISEE` | 互联网/网页 |
| `@LOCAL` | 本地文件 |
| `@PREV` | 前一个输出 |
| `@ARG` | 用户参数 |
| `@CONTEXT` | 当前上下文 |

---

## 在不同客户端中使用

### Claude / Codex (MCP)

```python
# 使用 Claude API
response = client.messages.create(
    model="claude-opus-4-6",
    messages=[{
        "role": "user",
        "content": "[LIST:@LOCAL|mch=\"*.py\"]=>[Π:READ]=>[Σ|sty=bullets,len=5]=>[Ω]"
    }]
)
```

### OpenClaw

```markdown
# 在 Agent 对话中使用
[LIST:@LOCAL|mch="*.md"]=>[Π:READ]=>[Σ|sty=bullets,len=3]=>[Ω]
```

### ChatGPT / Gemini

```
[LIST:@LOCAL|mch="*.js"]=>[Π:READ]=>[Σ|sty=summary]=>[Ω]
```

---

## 实用模板

### 模板 1：代码审查

```
[SCRP:@ISEE|url={{URL}}]=>[FMT|fmt=md]=>[Π:READ]=>[Σ|sty=bullets,ton=pro]=>[Ω]
```

### 模板 2：文档摘要

```
[READ:@LOCAL|path={{FILE}}]=>[Σ|sty=bullets,len=5]=>[Ω]
```

### 模板 3：批量处理

```
[LIST:@LOCAL|mch="{{PATTERN}}"]=>[Π:READ]=>[FMT|fmt=json]=>[Ω]
```

---

## Token 节省计算

### 使用脚本计算

```bash
python3 scripts/calculate_savings.py \
  --original "你的原始提示词" \
  --ilang "[LIST:@LOCAL|mch=\"*.md\"]=>[Π:READ]=>[Σ]=>[Ω]"
```

### 手动估算

| 原始长度 | 预期节省 |
|----------|----------|
| < 20 tokens | 20-30% |
| 20-50 tokens | 30-50% |
| 50-100 tokens | 40-60% |
| > 100 tokens | 50-65% |

---

## 常见问题

### Q: AI 能否正确理解所有 I-Lang 指令？
A: 对于简单任务（读取、格式化、总结），AI 理解率 >95%。复杂任务建议先用自然语言测试。

### Q: 与提示缓存相比哪个更省钱？
A: 
- 短提示 + 高频调用 → 提示缓存更好
- 长提示 + 低频调用 → I-Lang 更好

### Q: 支持自定义操作符吗？
A: 目前仅支持预定义操作符。未来版本将支持自定义。

---

## 参考资源

- 官网: https://ilang.ai
- 文档: https://ilang.ai/docs
- GitHub: (见 skill 元数据)

---

## 注意事项

1. **创意任务** — 压缩效果有限，保持自然语言
2. **复杂逻辑** — 多步推理任务不适合压缩
3. **测试验证** — 首次使用建议对比输出质量
