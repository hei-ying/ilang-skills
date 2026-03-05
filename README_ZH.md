# I-Lang — AI 原生压缩协议

将自然语言提示压缩为紧凑的结构化指令，节省 **40-65%** token。

## 特性

- 🚀 **Token 节省**: 40-65%
- 🔌 **多客户端支持**: Claude, Codex, OpenClaw, ChatGPT, Gemini
- 📦 **预定义模板**: 常用任务模板
- 🛠️ **CLI 工具**: Token 计算器、模板库

## 安装

```bash
# OpenClaw
npx clawhub install ilang

# 手动
git clone https://github.com/openclaw/ilang-skills.git ~/.openclaw/skills/ilang
```

## 快速开始

### 语法

```
[操作符:@目标|参数]=>[操作符|参数]=>[Ω]
```

### 示例

| 自然语言 | I-Lang |
|----------|--------|
| "提取网页并转Markdown" | `[SCRP:@ISEE\|url=tgt]=>[FMT\|fmt=md]=>[Ω]` |
| "读取所有md文件" | `[LIST:@LOCAL\|mch="*.md"]=>[Π:READ]=>[Σ]=>[Ω]` |
| "总结为3要点" | `[Σ:@PREV\|sty=bullets,len=3]` |

## 操作符

| 操作符 | 功能 |
|--------|------|
| SCRP | 网页抓取 |
| LIST | 文件列表 |
| READ | 读取内容 |
| FMT | 格式化 |
| Σ | 总结 |
| Π | 处理 |

## 使用

### 在 AI 对话中

```
[LIST:@LOCAL|mch="*.py"]=>[Π:READ]=>[Σ|sty=bullets,len=5]=>[Ω]
```

### CLI 工具

```bash
# Token 计算
python3 scripts/calculate_savings.py -o "原始" -i "[Σ:@PREV]=>[Ω]"

# 模板列表
python3 scripts/templates.py --list
```

## 参考

- 官网: https://ilang.ai
- 完整文档: [SKILL.md](./SKILL.md)
