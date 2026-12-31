#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""链存档安全归档/清理（2026-12-31）。

规则（用户确认的安全底线）：
  - 保留 `data/chain_history/` 下最近 60 个 SPY交易日 的全部标的链快照（所有 35 个目录统一按日期截止线）；
  - 额外硬保护：最近 14 个自然日内的文件永不删除；每个 ticker 永远保留最新 1 个文件；
  - 只处理整月都早于截止月的月份（至少保留 60 个交易日，实际约 60–80 个交易日，更安全）；
  - 删除前必须同时满足：
      1) 当月所有文件已打成 zip（含 sha256 manifest），上传 GitHub Releases 并**下载回来逐个校验 sha256/大小/清单**；
      2) 每个待删文件在本地 SQLite（chain_full_daily / chain_oi_daily）里的行数、OI 合计、Volume 合计与 CSV 完全一致；
  - 任一文件不满足 → 保留并在报告中标 BLOCKED；全部通过才删除工作区文件并提交推送。
  - 暂不处理 sessions/ 副本（只读保留，后续需要再纳入统一的库校验）。
"""

from __future__ import annotations

import argparse
import csv
import datetime
import gzip
import hashlib
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
HIST_DIR = ROOT / "data" / "chain_history"
CLOSES_SPY = ROOT / "data" / "closes" / "SPY.csv"
DEFAULT_DB = Path(os.environ.get("OPTION_ALERT_DB_DIR") or r"D:\git\EXTERNAL DATA\OPTION-ALERT-DB") / "options_eod.db"
REPORT_JSON = ROOT / "thesis" / "chain_prune_report.json"
REPORT_MD = ROOT / "thesis" / "chain_prune_report.md"
DEFAULT_REPO = os.environ.get("GITHUB_REPOSITORY") or "KKOO245/OPTION-ALERT"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def spy_trading_days() -> List[str]:
    if not CLOSES_SPY.exists():
        return []
    out = []
    with CLOSES_SPY.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            d = str(r.get("date") or "")[:10]
            if d and r.get("close"):
                out.append(d)
    return sorted(set(out))


def cutoff_date(days: int = 60) -> str:
    cal = spy_trading_days()
    if len(cal) <= days:
        return cal[0] if cal else ""
    return cal[-days]


def _iter_base_files() -> List[Dict[str, Any]]:
    out = []
    if not HIST_DIR.exists():
        return out
    for f in sorted(HIST_DIR.glob("*/*.csv.gz")):
        if f.parent.name.lower() == "sessions" or len(f.name) < 11:
            continue
        d = f.name[:10]
        try:
            datetime.date.fromisoformat(d)
        except ValueError:
            continue
        out.append({
            "path": f,
            "rel": str(f.relative_to(ROOT)).replace("\\", "/"),
            "ticker": f.parent.name.upper(),
            "date": d,
            "month": d[:7],
            "size": f.stat().st_size,
            "sha256": sha256_file(f),
        })
    return out


def select_candidates(files: List[Dict[str, Any]], cutoff: str, today: datetime.date,
                      protect_days: int = 14) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """返回 (candidates, kept_info)：候选=可进入归档/删除检查的旧文件；整月以后或受保护的不动。"""
    cutoff_month = cutoff[:7]
    protect_after = (today - datetime.timedelta(days=protect_days)).isoformat()
    # 每个 ticker 的最新文件（无论多旧）始终保留
    latest_by_ticker: Dict[str, str] = {}
    for f in files:
        if f["date"] > latest_by_ticker.get(f["ticker"], ""):
            latest_by_ticker[f["ticker"]] = f["date"]
    cands, kept = [], []
    for f in files:
        if f["month"] >= cutoff_month:
            continue  # 整月保留（含截止所在月）
        if f["date"] > protect_after:
            continue
        if f["date"] == latest_by_ticker.get(f["ticker"]):
            continue
        cands.append(f)
    return cands, kept


def _csv_agg(path: Path) -> Dict[str, Any]:
    with gzip.open(path, "rt", encoding="utf-8", errors="replace", newline="") as f:
        r = csv.DictReader(f)
        cols = set(r.fieldnames or [])
        n = 0
        oi = vol = 0.0
        for row in r:
            n += 1
            try:
                oi += float(row.get("openInterest") or 0)
            except (TypeError, ValueError):
                pass
            try:
                vol += float(row.get("volume") or 0)
            except (TypeError, ValueError):
                pass
    full = {"strike", "expiration", "right", "iv"}.issubset(cols)
    return {"n": n, "oi": oi, "vol": vol, "table": "chain_full_daily" if full else "chain_oi_daily"}


def verify_sqlite(db_path: Path, cands: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """逐文件核对 SQLite 聚合（行数/OI 合计/Volume 合计）；返回 (safe, blocked)。"""
    if not cands:
        return [], []
    if not db_path.exists():
        return [], [{"rel": c["rel"], "reason": f"SQLite 不存在: {db_path}"} for c in cands]
    con = sqlite3.connect(str(db_path))
    agg = {}
    groups = {}
    for c in cands:
        groups.setdefault((c["date"], c["ticker"]), []).append(c)
    dates = sorted({c["date"] for c in cands})
    for table in ("chain_full_daily", "chain_oi_daily"):
        if not dates:
            break
        q = (
            f"SELECT date, root, COUNT(*), SUM(open_interest), SUM(volume) FROM {table} "
            f"WHERE date >= ? AND date <= ? GROUP BY date, root"
        )
        for row in con.execute(q, (dates[0], dates[-1])):
            agg[(table, row[0], str(row[1]).upper())] = {"n": row[2], "oi": row[3] or 0.0, "vol": row[4] or 0.0}
    con.close()
    safe, blocked = [], []
    for c in cands:
        try:
            local = _csv_agg(c["path"])
        except Exception as e:  # noqa: BLE001
            blocked.append({"rel": c["rel"], "reason": f"CSV 读取失败: {e}"})
            continue
        if local["n"] == 0:
            blocked.append({"rel": c["rel"], "reason": "CSV 为空"})
            continue
        sql = agg.get((local["table"], c["date"], c["ticker"]))
        if not sql:
            blocked.append({"rel": c["rel"], "reason": f"SQLite {local['table']} 无该日期/标的记录"})
            continue
        ok_cnt = int(sql["n"]) == int(local["n"])
        ok_oi = abs(float(sql["oi"]) - float(local["oi"])) <= max(1.0, abs(local["oi"]) * 1e-6)
        ok_vol = abs(float(sql["vol"]) - float(local["vol"])) <= max(1.0, abs(local["vol"]) * 1e-6)
        if ok_cnt and ok_oi and ok_vol:
            c2 = dict(c, csv_n=local["n"], sql_n=int(sql["n"]))
            safe.append(c2)
        else:
            blocked.append({
                "rel": c["rel"],
                "reason": f"SQLite 不一致: csv(n={local['n']}, oi={local['oi']:.2f}, vol={local['vol']:.2f}) vs sql(n={sql['n']}, oi={float(sql['oi']):.2f}, vol={float(sql['vol']):.2f})",
            })
    return safe, blocked


def build_zips(files: List[Dict[str, Any]], months: List[str], out_dir: Path, cutoff: str) -> Dict[str, Dict[str, Any]]:
    """按整月打包（含 manifest.json）；返回 month -> {zip, sha256, manifest}。"""
    out_dir.mkdir(parents=True, exist_ok=True)
    result = {}
    for month in sorted(months):
        mfiles = [f for f in files if f["month"] == month]
        if not mfiles:
            continue
        manifest = {
            "schema": "chain_history_archive_v1",
            "month": month,
            "cutoff_date": cutoff,
            "files": [
                {"path": f["rel"].replace("data/chain_history/", "data/chain_history/"),
                 "size": f["size"], "sha256": f["sha256"]}
                for f in mfiles
            ],
        }
        zpath = out_dir / f"chain_history_{month}.zip"
        with zipfile.ZipFile(zpath, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for f in mfiles:
                zf.write(f["path"], f["rel"])
            zf.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=1))
        result[month] = {"zip": zpath, "sha256": sha256_file(zpath), "manifest": manifest}
    return result


def _api(method: str, url: str, token: str, data: bytes | None = None, content_type: str | None = None):
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "option-alert-chain-archive",
    }
    if content_type:
        headers["Content-Type"] = content_type
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read()
            return r.status, body
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def _download(url: str, token: str | None = None) -> bytes:
    headers = {"User-Agent": "option-alert-chain-archive", "Accept": "application/octet-stream"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()


def verify_zip_bytes(data: bytes, month: str, expected_manifest: Dict[str, Any]) -> Tuple[bool, str]:
    with tempfile.TemporaryDirectory() as tmp:
        zp = Path(tmp) / "a.zip"
        zp.write_bytes(data)
        try:
            with zipfile.ZipFile(zp) as zf:
                names = set(zf.namelist())
                if "manifest.json" not in names:
                    return False, "zip 缺 manifest.json"
                man = json.loads(zf.read("manifest.json").decode("utf-8"))
                if man.get("month") != expected_manifest.get("month") or man.get("files") != expected_manifest.get("files"):
                    return False, "zip 内部 manifest 与外部预期不一致"
                for item in man.get("files", []):
                    if item["path"] not in names:
                        return False, f"zip 缺文件 {item['path']}"
                    b = zf.read(item["path"])
                    if len(b) != item["size"]:
                        return False, f"大小不符 {item['path']}"
                    if hashlib.sha256(b).hexdigest() != item["sha256"]:
                        return False, f"sha256 不符 {item['path']}"
        except Exception as e:  # noqa: BLE001
            return False, f"zip 校验异常: {e}"
    return True, "ok"


def upload_and_verify(repo: str, token: str, month: str, zip_path: Path, sha256: str,
                      manifest: Dict[str, Any]) -> Tuple[bool, str, str]:
    tag = f"chain-history-{month}"
    asset_name = zip_path.name
    code, body = _api("GET", f"https://api.github.com/repos/{repo}/releases/tags/{tag}", token)
    if code == 404:
        payload = json.dumps({
            "tag_name": tag,
            "name": f"链存档归档 {month}",
            "body": f"OPTION-ALERT data/chain_history 月度归档（整月，含 manifest 与 sha256）。由本地归档任务自动上传。",
        }).encode("utf-8")
        code, body = _api("POST", f"https://api.github.com/repos/{repo}/releases", token, payload, "application/json")
        if code not in (200, 201):
            return False, "", f"创建 Release 失败 HTTP {code}: {body[:200]!r}"
    elif code != 200:
        return False, "", f"查询 Release 失败 HTTP {code}: {body[:200]!r}"
    rel = json.loads(body.decode("utf-8"))
    rel_id = rel["id"]
    assets = {a["name"]: a for a in rel.get("assets", [])}
    existing = assets.get(asset_name)
    if existing:
        try:
            data = _download(existing["browser_download_url"], token)
        except Exception as e:  # noqa: BLE001
            return False, "", f"下载已有资产失败: {e}"
        if hashlib.sha256(data).hexdigest() == sha256:
            ok, msg = verify_zip_bytes(data, month, manifest)
            return ok, existing["browser_download_url"], f"已有资产校验 {msg}"
        # 内容不同：删除旧资产后重传
        c, _ = _api("DELETE", f"https://api.github.com/repos/{repo}/releases/assets/{existing['id']}", token)
        if c not in (204, 404):
            return False, "", f"删除旧资产失败 HTTP {c}"
    upload_url = f"https://uploads.github.com/repos/{repo}/releases/{rel_id}/assets?name={asset_name}"
    with zip_path.open("rb") as f:
        up_data = f.read()
    code, body = _api("POST", upload_url, token, up_data, "application/zip")
    if code not in (200, 201):
        return False, "", f"上传资产失败 HTTP {code}: {body[:200]!r}"
    asset = json.loads(body.decode("utf-8"))
    url = asset["browser_download_url"]
    try:
        data = _download(url, token)
    except Exception as e:  # noqa: BLE001
        return False, url, f"上传后下载失败: {e}"
    if hashlib.sha256(data).hexdigest() != sha256:
        return False, url, "上传后下载 sha256 与本地不一致"
    ok, msg = verify_zip_bytes(data, month, manifest)
    return ok, url, f"上传并下载校验 {msg}"


def git_commit_deletions(no_push: bool = False) -> str:
    def git(*args: str):
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
    r = git("add", "-A", "data/chain_history")
    if git("diff", "--cached", "--quiet").returncode == 0:
        return "无可提交的链存档删除"
    if git("commit", "-m", "归档并清理超过保留期的链快照（保留最近60个交易日，已归档到 Releases）").returncode != 0:
        return "git commit 失败"
    if no_push:
        return "已本地提交（未推送）"
    p = git("pull", "--rebase", "--autostash")
    if p.returncode != 0:
        return f"git pull 失败: {p.stderr.strip()[:160]}"
    p = git("push")
    if p.returncode != 0:
        return f"git push 失败: {p.stderr.strip()[:160]}"
    return "已提交并推送链存档清理"


def run(days: int = 60, dry_run: bool = False, db_path: Path | None = None,
        repo: str = DEFAULT_REPO, token: str | None = None, no_push: bool = False) -> Dict[str, Any]:
    today = datetime.date.today()
    cutoff = cutoff_date(days)
    if not cutoff:
        raise SystemExit("缺少 data/closes/SPY.csv 交易日历，拒绝执行")
    files = _iter_base_files()
    cands, _ = select_candidates(files, cutoff, today)
    safe, blocked = verify_sqlite(db_path or DEFAULT_DB, cands)
    months = sorted({c["month"] for c in safe})
    report: Dict[str, Any] = {
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "cutoff_date": cutoff,
        "retention_trading_days": days,
        "total_files": len(files),
        "candidate_files": len(cands),
        "db_verified_files": len(safe),
        "blocked": blocked,
        "months": {},
        "deleted": [],
        "dry_run": dry_run,
        "release_results": {},
    }
    if months:
        out_dir = ROOT / "archive" / f"chain_history_{today:%Y%m%d}"
        zips = build_zips(files, months, out_dir, cutoff)
        for m, z in zips.items():
            mfiles = [f for f in files if f["month"] == m]
            msafe = [f["rel"] for f in safe if f["month"] == m]
            entry = {"zip": str(z["zip"]), "sha256": z["sha256"], "files": len(mfiles),
                     "safe_to_delete": len(msafe), "verified": False, "url": ""}
            if not dry_run:
                if not token:
                    entry["error"] = "缺少 GH_OPTION_ALERT_TOKEN，无法上传 Release"
                else:
                    ok, url, msg = upload_and_verify(repo, token, m, z["zip"], z["sha256"], z["manifest"])
                    entry["verified"] = bool(ok)
                    entry["url"] = url
                    entry["note"] = msg
            report["months"][m] = entry
    # 只有 Release 校验通过的月份里，且 SQLite 校验通过的文件才删除
    to_delete = []
    for f in safe:
        m = f["month"]
        if dry_run:
            to_delete.append(f)
        elif report["months"].get(m, {}).get("verified"):
            to_delete.append(f)
    report["deleted"] = [f["rel"] for f in to_delete]
    if to_delete and not dry_run:
        for f in to_delete:
            try:
                f["path"].unlink()
            except OSError as e:
                report.setdefault("delete_errors", []).append(f"{f['rel']}: {e}")
        report["git"] = git_commit_deletions(no_push=no_push)
    REPORT_JSON.parent.mkdir(parents=True, exist_ok=True)
    REPORT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [
        "# 链存档归档/清理报告", "",
        f"- 生成：{report['generated_at']}；交易日截止线：{cutoff}（保留最近 {days} 个 SPY 交易日；整月粒度 = 实际保留更久）",
        f"- 总文件 {len(files)}；候选旧文件 {len(cands)}；SQLite 校验通过 {len(safe)}；被阻止 {len(blocked)}",
        f"- 删除文件数：{len(to_delete)}；dry_run={dry_run}",
        f"- 月份归档：{json.dumps(report['months'], ensure_ascii=False)}",
        f"- git：{report.get('git', '（未执行）')}",
    ]
    if blocked:
        md += ["", "## 被阻止文件（前 50 条）"] + [f"- {b['rel']}: {b['reason']}" for b in blocked[:50]]
    REPORT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    return report


def main() -> int:
    ap = argparse.ArgumentParser(description="链存档安全归档/清理（保留最近 60 个交易日）")
    ap.add_argument("--days", type=int, default=60)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--db", default=str(DEFAULT_DB))
    ap.add_argument("--repo", default=DEFAULT_REPO)
    ap.add_argument("--no-push", action="store_true")
    args = ap.parse_args()
    token = os.environ.get("GH_OPTION_ALERT_TOKEN") or os.environ.get("GITHUB_TOKEN")
    rep = run(args.days, args.dry_run, Path(args.db), args.repo, token, args.no_push)
    print(json.dumps({
        "cutoff": rep["cutoff_date"], "candidates": rep["candidate_files"],
        "db_verified": rep["db_verified_files"], "blocked": len(rep["blocked"]),
        "months": {k: {kk: vv for kk, vv in v.items() if kk in ("files", "safe_to_delete", "verified", "url", "error", "note")} for k, v in rep["months"].items()},
        "deleted": len(rep["deleted"]), "git": rep.get("git"), "dry_run": rep["dry_run"],
    }, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
