"""Patreon API 示例（Patreon API in Python）。

  python main.py explore podcasts --out creators.csv       # 按分类找创作者 / explore
  python main.py profile "<创作者短名>" --out profile.json # 创作者资料 / profile
  python main.py posts "<创作者短名>" --out posts.csv      # 创作者帖子 / posts
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("explore", help="按分类浏览创作者 / creators in a category")
    e.add_argument("category")
    pr = sub.add_parser("profile", help="创作者资料和档位 / creator profile and tiers")
    pr.add_argument("username")
    po = sub.add_parser("posts", help="创作者的公开帖子 / a creator's posts")
    po.add_argument("username")
    for x in (e, pr, po):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "explore":
        rows, charged = fetch("explore", {"category": a.category})
    elif a.cmd == "profile":
        rows, charged = fetch("profile", {"username": a.username})
    else:
        rows, charged = fetch("user_posts", {"username": a.username})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
