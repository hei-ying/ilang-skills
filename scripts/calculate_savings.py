#!/usr/bin/env python3
"""
I-Lang Token 计算器
计算原始提示词 vs I-Lang 压缩后的 token 节省
"""

import argparse
import json
import tiktoken
from typing import Dict, Tuple

# 常用模型的 token 估算（平均）
TOKEN_ESTIMATES = {
    "english": lambda x: int(x / 4),  # 英语：4 字符 ≈ 1 token
    "chinese": lambda x: int(x / 2),  # 中文：2 字符 ≈ 1 token
    "mixed": lambda x: int(x / 3.5),  # 混合：3.5 字符 ≈ 1 token
}

def count_tokens(text: str, model: str = "claude") -> int:
    """计算 token 数量"""
    try:
        # 尝试使用 tiktoken
        enc = tiktoken.get_encoding("cl100k_base")
        return len(enc.encode(text))
    except:
        # 回退到估算
        if any('\u4e00' <= c <= '\u9fff' for c in text):
            return TOKEN_ESTIMATES["chinese"](len(text))
        return TOKEN_ESTIMATES["english"](len(text))

def calculate_savings(original: str, ilang: str) -> Dict:
    """计算 token 节省"""
    orig_tokens = count_tokens(original)
    ilang_tokens = count_tokens(ilang)
    
    saved = orig_tokens - ilang_tokens
    percentage = (saved / orig_tokens * 100) if orig_tokens > 0 else 0
    
    # 估算成本节省 (基于 Claude Haiku 价格)
    cost_per_1k = 0.00025  # 输入
    savings = (saved / 1000) * cost_per_1k
    
    return {
        "original": {
            "text": original,
            "tokens": orig_tokens,
            "chars": len(original)
        },
        "ilang": {
            "text": ilang,
            "tokens": ilang_tokens,
            "chars": len(ilang)
        },
        "savings": {
            "tokens": saved,
            "percentage": round(percentage, 1),
            "estimated_cost_usd": round(savings, 6)
        }
    }

def interactive_mode():
    """交互模式"""
    print("=" * 50)
    print("I-Lang Token 计算器")
    print("=" * 50)
    print()
    
    while True:
        print("\n选项:")
        print("1. 计算 token 节省")
        print("2. 查看语法示例")
        print("3. 退出")
        
        choice = input("\n选择: ").strip()
        
        if choice == "1":
            original = input("\n原始提示词: ").strip()
            ilang = input("I-Lang 指令: ").strip()
            
            if original and ilang:
                result = calculate_savings(original, ilang)
                print("\n" + "=" * 50)
                print("结果:")
                print(f"原始 token: {result['original']['tokens']}")
                print(f"I-Lang token: {result['ilang']['tokens']}")
                print(f"节省: {result['savings']['tokens']} tokens ({result['savings']['percentage']}%)")
                print(f"估算成本节省: ${result['savings']['estimated_cost_usd']:.6f}")
        elif choice == "2":
            print("\n语法示例:")
            examples = [
                ("提取网页并转Markdown", "[SCRP:@ISEE|url=tgt]=>[FMT|fmt=md]=>[Ω]"),
                ("读取并合并md文件", "[LIST:@LOCAL|mch=\"*.md\"]=>[Π:READ]=>[Σ]=>[Ω]"),
                ("总结为3个要点", "[Σ:@PREV|sty=bullets,len=3,ton=pro]=>[Ω]"),
            ]
            for i, (desc, syntax) in enumerate(examples, 1):
                print(f"\n{i}. {desc}")
                print(f"   {syntax}")
        elif choice == "3":
            break

def main():
    parser = argparse.ArgumentParser(description="I-Lang Token 计算器")
    parser.add_argument("--original", "-o", help="原始提示词")
    parser.add_argument("--ilang", "-i", help="I-Lang 指令")
    parser.add_argument("--interactive", "-I", action="store_true", help="交互模式")
    parser.add_argument("--json", "-j", action="store_true", help="JSON 输出")
    
    args = parser.parse_args()
    
    if args.interactive or (not args.original and not args.ilang):
        interactive_mode()
    elif args.original and args.ilang:
        result = calculate_savings(args.original, args.ilang)
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(f"原始: {result['original']['tokens']} tokens")
            print(f"I-Lang: {result['ilang']['tokens']} tokens")
            print(f"节省: {result['savings']['tokens']} tokens ({result['savings']['percentage']}%)")

if __name__ == "__main__":
    main()
