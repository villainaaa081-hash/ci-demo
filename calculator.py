# -*- coding: utf-8 -*-
"""CI 练习用的小工具函数——都是你之前练过的。"""


def safe_int(x, default=0):
    """能转成整数就返回整数，转不了返回 default。"""
    try:
        return int(x)
    except (TypeError, ValueError):
        return default


def pick_failed(records):
    """把 status 为 fail 的记录挑出来。"""
    return [r for r in records if r.get("status") == "fail"]


def make_line(case, genes, hit):
    """把一个 case 的结果拼成一行文本。"""
    gene_text = "/".join(genes)
    result = "HIT" if hit else "MISS"
    return f"{case}\t{gene_text}\t{result}"
