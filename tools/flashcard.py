# -*- coding: utf-8 -*-
"""术语闪卡抽背器 —— 从《11-面试英语术语表.md》随机抽词背全拼
用法: python flashcard.py [术语表路径]
命令: 回车=看答案 | n=下一个 | q=退出（结尾显示战绩）
"""
import random, re, sys, os

DEFAULT = r"C:\Users\lx\Desktop\agent\agent\工作\求职冲刺-2027春招\11-面试英语术语表.md"

def load_terms(path):
    """解析 markdown 表格行: | 缩写 | 全拼 | 中文 |"""
    terms = []
    for line in open(path, encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0] and not set(cells[0]) <= {"-", " ", ":"}:
            if re.search(r"[A-Za-z]", cells[0]):  # 只收含英文的行
                terms.append((cells[0], cells[1], cells[2]))
    return terms

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT
    if not os.path.exists(path):
        sys.exit(f"找不到术语表: {path}")
    terms = load_terms(path)
    print(f"📋 已加载 {len(terms)} 个术语（来源: {os.path.basename(path)}）")
    random.shuffle(terms)
    known = 0
    for i, (abbr, full, cn) in enumerate(terms, 1):
        print(f"\n[{i}/{len(terms)}]  {abbr}")
        cmd = input("  回车看答案 / q 退出 > ").strip().lower()
        if cmd == "q":
            break
        print(f"  ✅ {full}\n    {cn}")
        if input("  这次答上了吗? (y=是/其他=没) > ").strip().lower() == "y":
            known += 1
    print(f"\n🏁 战绩: {known}/{len(terms)} —— 错的明天再来一轮")

if __name__ == "__main__":
    main()
