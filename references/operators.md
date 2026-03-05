# I-Lang 操作符详解

## 完整操作符列表

### 1. SCRP — 网页抓取

```bash
[SCRP:@ISEE|url=https://example.com]=>[Ω]
```

| 参数 | 类型 | 说明 |
|------|------|------|
| url | string | 目标 URL |
| sel | string | CSS 选择器 (可选) |
| fmt | string | 输出格式: md, txt, json |

### 2. LIST — 文件列表

```bash
[LIST:@LOCAL|mch="*.md"]
[LIST:@LOCAL|path=/docs|mch="*.py"]
```

| 参数 | 类型 | 说明 |
|------|------|------|
| path | string | 目录路径 |
| mch | string | 文件匹配模式 |
| rec | boolean | 递归搜索 |

### 3. READ — 读取内容

```bash
[READ:@LOCAL|path=readme.md]=>[Ω]
[READ:@LOCAL|mch="*.json]=>[Ω]
```

| 参数 | 类型 | 说明 |
|------|------|------|
| path | string | 文件路径 |
| mch | string | 文件匹配模式 |
| enc | string | 编码: utf-8, gbk |

### 4. FMT — 格式化

```bash
[FMT:@PREV|fmt=md]=>[Ω]
[FMT:@PREV|fmt=json|schema=person]=>[Ω]
```

| 参数 | 类型 | 说明 |
|------|------|------|
| fmt | string | 目标格式: md, txt, json, html |
| schema | string | JSON Schema (可选) |

### 5. Σ (Sigma) — 总结

```bash
[Σ:@PREV|sty=bullets,len=3]=>[Ω]
[Σ:@PREV|sty=summary,len=50]=>[Ω]
```

| 参数 | 类型 | 说明 |
|------|------|------|
| sty | string | 风格: bullets, summary, pro |
| len | number | 要点数量或长度 |
| ton | string | 语气: pro, casual, tech |

### 6. Π (Pi) — 处理

```bash
[Π:@PREV|op=merge]=>[Ω]
[Π:@PREV|op=filter|type=code]=>[Ω]
```

| 参数 | 类型 | 说明 |
|------|------|------|
| op | string | 操作: merge, filter, sort, dedup |
| type | string | 类型: code, text, comment |
| key | string | 排序键 (op=sort 时) |

---

## 预定义引用

| 引用 | 含义 | 示例 |
|------|------|------|
| @ISEE | 互联网/网页 | @ISEE\|url=... |
| @LOCAL | 本地文件 | @LOCAL\|path=... |
| @PREV | 前一个输出 | @PREV |
| @ARG | 用户参数 | @ARG\|name=user |
| @CONTEXT | 当前上下文 | @CONTEXT |

---

## 输出标记

| 标记 | 说明 |
|------|------|
| Ω | 标准输出 |
| Ω:err | 错误输出 |
| Ω:debug | 调试信息 |

---

## 链式调用

### 简单链

```
[A]=>[B]=>[C]=>[Ω]
```

### 并行链

```
[[A]|[B]]=>[C]=>[Ω]
```

### 条件链

```
[A]=>[IF|cond=...|then=B|else=C]=>[Ω]
```

---

## 高级用法

### 变量

```
[SET:var=name|value={{USER_INPUT}}]=>[READ:@LOCAL|path={{var}}]=>[Ω]
```

### 循环

```
[LOOP:@LOCAL|mch="*.md"]=>[READ]=>[Σ]=>[Ω]
```

### 错误处理

```
[READ:@LOCAL|path=file.md]=>[CATCH|onerror=skip]=>[Σ]=>[Ω]
```
