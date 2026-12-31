# -*- coding: utf-8 -*-
import datetime
import tempfile
from pathlib import Path

from scripts import archive_eod as ae


def test_iv_rebuild_due_interval():
    due, _ = ae._iv_rebuild_due(None, 7, datetime.date(2026, 12, 31))
    assert due is True  # 无历史记录，先执行一次
    due, _ = ae._iv_rebuild_due(datetime.date(2026, 12, 30), 7, datetime.date(2026, 12, 31))
    assert due is False  # 1 天前
    due, _ = ae._iv_rebuild_due(datetime.date(2026, 12, 24), 7, datetime.date(2026, 12, 31))
    assert due is True   # 满 7 天
    due, _ = ae._iv_rebuild_due(datetime.date(2026, 12, 25), 7, datetime.date(2026, 12, 31))
    assert due is False  # 6 天


def test_backup_due_interval():
    old = ae.BACKUP_DIR
    with tempfile.TemporaryDirectory() as tmp:
        try:
            ae.BACKUP_DIR = Path(tmp)
            due, _ = ae._backup_due(14, datetime.date(2026, 12, 30))
            assert due is True  # 无历史备份
            (Path(tmp) / "options_eod_20261205.db").write_bytes(b"x")
            due, _ = ae._backup_due(14, datetime.date(2026, 12, 10))
            assert due is False  # 5 天前
            due, _ = ae._backup_due(14, datetime.date(2026, 12, 19))
            assert due is True   # 14 天满期
            due, _ = ae._backup_due(14, datetime.date(2026, 12, 30))
            assert due is True
        finally:
            ae.BACKUP_DIR = old
