# -*- coding: utf-8 -*-
"""机会雷达机械检查（简报 / 可视化报告共用）。

只做状态计算：Setup 是否触发、验证卡、事件窗口标记；不做方向判断。
输出结构：
  {ticker: {"checked": [...], "triggered": [{setup_id, card}],
            "event_window": {flags, window_days}, "error"?: str}}
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


def _default_config_root() -> Path:
    return Path(__file__).resolve().parent.parent / "config"


def radar_statuses(
    data_root: Path,
    loaded: Iterable[Tuple[str, Dict[str, Any]]],
    config_root: Optional[Path] = None,
) -> Dict[str, Dict[str, Any]]:
    """对每个 (ticker, snapshot) 做机械检查，返回状态字典。"""
    loaded = list(loaded)
    config_root = Path(config_root) if config_root else _default_config_root()
    try:
        from engine import yaml_mini
        from engine.setup_detector import SetupDetector
        from engine.thesis_logger import EventStore
        from engine.episode import EpisodeClusterer
        from engine.eval_data import trading_calendar_from_closes
        from engine.schema import parse_horizon
        from validation.setup_eval import setup_validation_card
    except Exception as e:  # noqa: BLE001
        return {t.upper(): {"error": f"Setup 检测模块不可用：{e}", "checked": []}
                for t, _ in loaded}

    try:
        checked = [s["setup_id"] for s in yaml_mini.load(config_root / "setups.yaml")["setups"]]
    except Exception:  # noqa: BLE001
        checked = ["A", "B1", "B2", "C"]

    store = EventStore(data_root)
    try:
        model = store.read_model(verify=False)
        cal = trading_calendar_from_closes(store.root) or None
        eps: List[Dict[str, Any]] = EpisodeClusterer(store).cluster(
            model["events"], trading_days=cal
        )
    except Exception:  # noqa: BLE001
        eps = []

    detector = SetupDetector(str(config_root))
    out: Dict[str, Dict[str, Any]] = {}
    for t, snap in loaded:
        key = str(t).upper()
        ew = (snap.get("p3") or {}).get("event_flag") or {}
        base: Dict[str, Any] = {
            "checked": checked,
            "triggered": [],
            "event_window": {
                "flags": ew.get("flags") or [],
                "window_days": ew.get("window_days"),
            },
        }
        try:
            events, _audits = detector.detect(snap)
        except Exception as e:  # noqa: BLE001
            out[key] = {**base, "error": f"Setup 检测异常：{e}"}
            continue
        trig = []
        for ev in events:
            sid = ev.get("setup_id") or "?"
            card = None
            try:
                pt = ev.get("primary_target") or {}
                metric = pt.get("metric")
                if metric:
                    card = setup_validation_card(
                        eps, store.root, sid, metric, pt.get("direction"),
                        float(pt.get("threshold")), parse_horizon(pt.get("horizon", "3D")),
                    )
            except Exception:  # noqa: BLE001
                card = None
            trig.append({"setup_id": sid, "card": card})
        out[key] = {**base, "triggered": trig}
    return out
