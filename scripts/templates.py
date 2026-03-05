#!/usr/bin/env python3
"""
I-Lang 预定义模板库
提供常用任务的压缩模板
"""

TEMPLATES = {
    # ===== 网页操作 =====
    "scrape_markdown": {
        "name": "抓取网页转 Markdown",
        "original": "请抓取这个网页的内容并转换为 Markdown 格式",
        "ilang": "[SCRP:@ISEE|url={{URL}}]=>[FMT|fmt=md]=>[Ω]",
        "category": "web",
        "savings": "55-60%"
    },
    "scrape_summary": {
        "name": "抓取网页并总结",
        "original": "请抓取这个网页的内容，然后用3个要点总结",
        "ilang": "[SCRP:@ISEE|url={{URL}}]=>[Σ|sty=bullets,len=3]=>[Ω]",
        "category": "web",
        "savings": "50-55%"
    },
    
    # ===== 文件操作 =====
    "list_md": {
        "name": "列出所有 Markdown 文件",
        "original": "列出当前目录下的所有 .md 文件",
        "ilang": "[LIST:@LOCAL|mch=\"*.md\"]=>[Ω]",
        "category": "file",
        "savings": "60-65%"
    },
    "merge_md": {
        "name": "合并所有 Markdown 文件",
        "original": "读取当前目录下的所有 .md 文件并合并成一个文件",
        "ilang": "[LIST:@LOCAL|mch=\"*.md\"]=>[Π:READ]=>[Σ]=>[Ω]",
        "category": "file",
        "savings": "62-68%"
    },
    "read_code": {
        "name": "读取代码文件",
        "original": "读取这个代码文件并解释其功能",
        "ilang": "[READ:@LOCAL|path={{FILE}}]=>[Σ|sty=bullets,len=5]=>[Ω]",
        "category": "file",
        "savings": "45-50%"
    },
    
    # ===== 总结操作 =====
    "summary_bullets": {
        "name": "总结为要点",
        "original": "用3个专业风格的要点总结上述内容",
        "ilang": "[Σ:@PREV|sty=bullets,len=3,ton=pro]=>[Ω]",
        "category": "summary",
        "savings": "50-55%"
    },
    "summary_short": {
        "name": "简短总结",
        "original": "用不超过50个字简要总结上述内容",
        "ilang": "[Σ:@PREV|sty=summary,len=50]=>[Ω]",
        "category": "summary",
        "savings": "40-45%"
    },
    "summary_code": {
        "name": "代码审查摘要",
        "original": "审查这段代码并提供改进建议，用要点形式列出",
        "ilang": "[Σ:@PREV|sty=bullets,len=5,ton=pro]=>[Ω]",
        "category": "summary",
        "savings": "48-52%"
    },
    
    # ===== 格式化操作 =====
    "to_json": {
        "name": "转为 JSON",
        "original": "将上述内容转换为 JSON 格式",
        "ilang": "[FMT:@PREV|fmt=json]=>[Ω]",
        "category": "format",
        "savings": "55-60%"
    },
    "to_markdown": {
        "name": "转为 Markdown",
        "original": "将上述内容转换为 Markdown 格式",
        "ilang": "[FMT:@PREV|fmt=md]=>[Ω]",
        "category": "format",
        "savings": "50-55%"
    },
    
    # ===== 处理操作 =====
    "filter_code": {
        "name": "过滤代码内容",
        "original": "从上述内容中只提取代码部分",
        "ilang": "[Π:@PREV|op=filter|type=code]=>[Ω]",
        "category": "process",
        "savings": "45-50%"
    },
    "merge_content": {
        "name": "合并内容",
        "original": "将所有提供的内容合并在一起",
        "ilang": "[Π:@PREV|op=merge]=>[Ω]",
        "category": "process",
        "savings": "40-45%"
    },
}

def list_templates(category: str = None):
    """列出模板"""
    if category:
        templates = {k: v for k, v in TEMPLATES.items() if v["category"] == category}
    else:
        templates = TEMPLATES
    
    print(f"\n{'='*60}")
    print(f"I-Lang 模板库 ({len(templates)} 个)")
    print(f"{'='*60}\n")
    
    for key, t in templates.items():
        print(f"📋 {t['name']}")
        print(f"   类别: {t['category']} | 节省: {t['savings']}")
        print(f"   原始: {t['original'][:50]}...")
        print(f"   I-Lang: {t['ilang']}")
        print()

def get_template(key: str) -> dict:
    """获取模板"""
    return TEMPLATES.get(key)

def search_templates(query: str):
    """搜索模板"""
    results = []
    query = query.lower()
    
    for key, t in TEMPLATES.items():
        if query in t["name"].lower() or query in t["original"].lower():
            results.append((key, t))
    
    return results

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--list":
            list_templates()
        elif sys.argv[1] == "--category" and len(sys.argv) > 2:
            list_templates(sys.argv[2])
        elif sys.argv[1] == "--search" and len(sys.argv) > 2:
            results = search_templates(sys.argv[2])
            for key, t in results:
                print(f"\n{key}: {t['name']}")
                print(f"  I-Lang: {t['ilang']}")
        else:
            print("用法:")
            print("  python3 templates.py --list              # 列出所有")
            print("  python3 templates.py --category web      # 按类别")
            print("  python3 templates.py --search markdown   # 搜索")
    else:
        list_templates()
