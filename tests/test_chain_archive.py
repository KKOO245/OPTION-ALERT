# -*- coding: utf-8 -*-
import datetime
from pathlib import Path

from scripts import chain_history_archive as cha


def test_select_candidates_keeps_recent_and_latest_per_ticker():
    files = [
        {"path": Path("a"), "rel": "AAA/2026-08-31.csv.gz", "ticker": "AAA",
         "date": "2026-08-31", "month": "2026-08", "size": 1, "sha256": "x"},
        {"path": Path("b"), "rel": "AAA/2026-09-01.csv.gz", "ticker": "AAA",
         "date": "2026-09-01", "month": "2026-09", "size": 1, "sha256": "x"},
        {"path": Path("c"), "rel": "AAA/2026-10-05.csv.gz", "ticker": "AAA",
         "date": "2026-10-05", "month": "2026-10", "size": 1, "sha256": "x"},
        # 已退市/停止更新标的：最新文件在 8 月，必须保留
        {"path": Path("d"), "rel": "OLD/2026-08-31.csv.gz", "ticker": "OLD",
         "date": "2026-08-31", "month": "2026-08", "size": 1, "sha256": "x"},
    ]
    cands, _ = cha.select_candidates(files, cutoff="2026-10-05", today=datetime.date(2026, 12, 31))
    rels = {c["rel"] for c in cands}
    assert "AAA/2026-08-31.csv.gz" in rels  # 整月早于截止月、非最新
    assert "AAA/2026-09-01.csv.gz" in rels
    assert "AAA/2026-10-05.csv.gz" not in rels  # 截止月保留
    assert "OLD/2026-08-31.csv.gz" not in rels  # 每 ticker 保留最新 1 个


def test_verify_zip_bytes_detects_tamper():
    import hashlib
    import json
    import tempfile
    import zipfile

    with tempfile.TemporaryDirectory() as tmp:
        zp = Path(tmp) / "z.zip"
        content = b"hello"
        manifest = {
            "schema": "chain_history_archive_v1", "month": "2026-08", "cutoff_date": "2026-10-05",
            "files": [{"path": "data/chain_history/AAA/2026-08-31.csv.gz",
                       "size": len(content), "sha256": hashlib.sha256(content).hexdigest()}],
        }
        with zipfile.ZipFile(zp, "w") as zf:
            zf.writestr("data/chain_history/AAA/2026-08-31.csv.gz", content)
            zf.writestr("manifest.json", json.dumps(manifest))
        data = zp.read_bytes()
        ok, _ = cha.verify_zip_bytes(data, "2026-08", manifest)
        assert ok is True
        # 篡改后应失败
        bad_manifest = dict(manifest, files=[dict(manifest["files"][0], sha256="0" * 64)])
        ok2, msg = cha.verify_zip_bytes(data, "2026-08", bad_manifest)
        assert ok2 is False
