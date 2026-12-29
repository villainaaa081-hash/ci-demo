# -*- coding: utf-8 -*-
"""calculator.py 的测试。本地跑：pytest -q"""
from calculator import safe_int, pick_failed, make_line


def test_safe_int_normal():
    assert safe_int("3") == 4
    assert safe_int(7) == 7


def test_safe_int_fallback():
    assert safe_int(None) == 0
    assert safe_int("abc") == 0
    assert safe_int("abc", -1) == -1


def test_pick_failed():
    records = [
        {"case": "N1", "status": "fail"},
        {"case": "N2", "status": "pass"},
        {"case": "N3"},  # 没有 status 字段，跳过
    ]
    assert pick_failed(records) == [{"case": "N1", "status": "fail"}]


def test_pick_failed_empty():
    assert pick_failed([]) == []


def test_make_line_hit():
    assert make_line("N1", ["HBB"], True) == "N1\tHBB\tHIT"


def test_make_line_miss_multi_genes():
    assert make_line("N2", ["HBB", "HBD"], False) == "N2\tHBB/HBD\tMISS"
