"""Build design_template-compatible JSON configs from raw RunRecords and export HTML."""

from __future__ import annotations

import datetime as dt
import html
import json
import re
import subprocess
from pathlib import Path
from typing import Any

from .env import resolve_setting
from .schema import RunRecord, diagnose_bottlenecks


def load_experiment_runs(exp_dir: str | Path) -> list[tuple[str, Path, RunRecord]]:
    """Load all run_record.json files under <exp_dir>/raw/ in deterministic order."""
    exp_path = Path(exp_dir).resolve()
    raw_dir = exp_path / "raw"
    search_root = raw_dir if raw_dir.is_dir() else exp_path
    loaded: list[tuple[str, Path, RunRecord]] = []
    for path in sorted(search_root.rglob("run_record.json")):
        if not path.is_file():
            continue
        run = RunRecord.load(path)
        label = run.run_id or path.parent.name
        loaded.append((label, path, run))
    if not loaded:
        raise FileNotFoundError(f"No run_record.json files found under {search_root}")
    return loaded


_CONC_TOK_RE = re.compile(r"^conc(\d+)_tok_per_s$")


def _format_throughput(run: RunRecord) -> str:
    if run.status != "ok":
        return "—"
    conc_matches: list[tuple[int, Any]] = []
    for key, val in run.metrics.items():
        match = _CONC_TOK_RE.match(key)
        if match and val is not None:
            conc_matches.append((int(match.group(1)), val))
    conc_matches.sort(key=lambda item: item[0])

    selected_conc: tuple[int, Any] | None = None
    if conc_matches:
        if run.batch_size > 1:
            selected_conc = next((item for item in conc_matches if item[0] == run.batch_size), conc_matches[-1])
        else:
            selected_conc = conc_matches[-1]

    base_tok = run.metrics.get("tok_per_s") if "tok_per_s" in run.metrics else run.metrics.get("tokens_per_sec")
    if base_tok is not None and selected_conc is not None:
        conc_n, conc_val = selected_conc
        return f"{base_tok} / {conc_val} tok/s (c{conc_n})"
    if selected_conc is not None:
        conc_n, conc_val = selected_conc
        return f"{conc_val} tok/s (c{conc_n})"
    if base_tok is not None:
        return f"{base_tok} tok/s"
    if "steps_per_s" in run.metrics:
        return f"{run.metrics['steps_per_s']} step/s"
    if "seconds_per_image" in run.metrics:
        return f"{run.metrics['seconds_per_image']} s/img"
    if "s_per_step" in run.metrics:
        return f"{run.metrics['s_per_step']} s/step"
    if "s_per_fwd" in run.metrics:
        return f"{run.metrics['s_per_fwd']} s/fwd"
    if "hz" in run.metrics:
        return f"{run.metrics['hz']} Hz"
    if "samples_per_sec" in run.metrics:
        return f"{run.metrics['samples_per_sec']} samples/s"
    if "rtf" in run.metrics:
        return f"{run.metrics['rtf']} RTF"
    if "e2e_s" in run.metrics:
        return f"{run.metrics['e2e_s']} s"
    if run.output_tokens > 0 and run.active_ms > 0:
        return f"{1000.0 * run.output_tokens / run.active_ms:.1f} tok/s"
    return "—"


def _is_quality_degraded(run: RunRecord, label: str = "") -> bool:
    if run.metrics.get("quality_degraded") or run.quality.get("quality_degraded"):
        return True
    if str(run.metrics.get("visual_check", "")).strip().lower() == "fail":
        return True
    if str(run.quality.get("visual_check", "")).strip().lower() == "fail":
        return True
    return "degraded" in (run.run_id or label or "").lower()


def _status_tone(status: str) -> str:
    if status == "ok":
        return "ok"
    if status == "oom":
        return "fail"
    return "warn"


def build_unit_a_config(
    exp_dir: str | Path,
    *,
    title: str | None = None,
    purpose_text: str | None = None,
    date_str: str | None = None,
) -> dict[str, Any]:
    """Generate a Unit A config strictly satisfying design_template correspondence rules."""
    exp_path = Path(exp_dir).resolve()
    entries = load_experiment_runs(exp_path)

    models = sorted({r.model_id for _, _, r in entries})
    gpus = sorted({r.gpu for _, _, r in entries})
    modes = sorted({r.mode for _, _, r in entries})
    is_single = len(entries) == 1

    # Ensure unique row labels matching setup.variableItems 1:1
    labels: list[str] = []
    seen: dict[str, int] = {}
    for raw_label, _, _ in entries:
        idx = seen.get(raw_label, 0)
        seen[raw_label] = idx + 1
        labels.append(raw_label if idx == 0 else f"{raw_label} ({idx + 1})")

    metric_defs = [
        ("Active Time (ms)", "Cold start를 제외한 실제 추론/학습 소요 시간", "zone-a"),
        ("Peak VRAM (MiB)", "실행 중 관측된 최대 GPU 메모리 점유량", "zone-b"),
        ("Primary Throughput", "모델·모드별 핵심 처리 속도 (tok/s, step/s, Hz 등)", "zone-c"),
        ("Status", "실행 성공 여부 및 검증 상태", "ok"),
    ]

    controlled = [
        f"모델: {', '.join(models)}",
        f"GPU: {', '.join(gpus)}",
        f"실행 모드: {', '.join(modes)}",
    ]

    rows = []
    repro_links = []
    limits_items: list[str] = []
    if is_single:
        single_level = entries[0][2].record_level
        if single_level == "verified_run":
            limits_items.append("단발 실측(verified_run) 기록으로, Baseline 대비 상대 비교는 포함되지 않음.")
        elif single_level == "analyzed":
            limits_items.append("단일 분석(analyzed) 기록으로, Baseline 대비 상대 비교는 포함되지 않음.")
        else:
            limits_items.append(
                f"미검증 참조({single_level}) 단일 기록으로, 실제 GPU 재현 검증 및 Baseline 상대 비교가 포함되지 않음."
            )
    elif any(r.record_level == "unverified_ref" for _, _, r in entries):
        limits_items.append("일부 항목은 미검증 참조(unverified_ref) 기록으로, 직접 실측 검증이 필요함.")

    for label, path, run in zip(labels, [p for _, p, _ in entries], [r for _, _, r in entries]):
        rel_path = path.relative_to(exp_path).as_posix()
        repro_links.append({"label": f"{label} (run_record.json)", "href": rel_path})
        for art in run.artifacts:
            art_rel = (path.parent / art.path).relative_to(exp_path).as_posix()
            repro_links.append({"label": f"{label} · {art.label} ({art.kind})", "href": art_rel})

        vram_str = f"{run.peak_gpu_memory_mib:.0f}" if run.peak_gpu_memory_mib is not None else "미측정"
        if _is_quality_degraded(run, label):
            status_str = f"{run.status} ({run.record_level} · quality degraded)"
            status_tone = "warn" if run.status == "ok" else _status_tone(run.status)
        else:
            status_str = f"{run.status} ({run.record_level})"
            status_tone = _status_tone(run.status)
        rows.append({
            "label": label,
            "targetRef": label,
            "cells": [
                {"value": f"{run.active_ms:.1f}", "align": "right"},
                {"value": vram_str, "align": "right"},
                {"value": _format_throughput(run), "align": "right"},
                {"value": status_str, "tone": status_tone},
            ],
        })

        findings = diagnose_bottlenecks(run)
        if findings:
            limits_items.append(f"{label}: 자동 진단 플래그 — {', '.join(findings)}")

    if not limits_items:
        limits_items.append("자동 진단 기준 특이 병목 없음. 조건(배치·해상도·컨텍스트) 변화 시 재계측 필요.")

    return {
        "template": "unit-a",
        "title": title or f"{', '.join(models)} — {', '.join(gpus)} 최적화 실측 리포트",
        "purposes": [
            {
                "id": "p1",
                "text": purpose_text
                or (
                    "단일 실행 조합의 실제 VRAM·속도 및 안정성을 확인한다."
                    if is_single
                    else "최적화 조합별 VRAM·속도·안정성 차이를 동일 기준으로 비교한다."
                ),
            }
        ],
        "setups": [
            {
                "purposeId": "p1",
                "title": "실측 대상 및 통제 조건",
                "action": "각 실행 조합을 외부 HardwareProbe로 감싸 측정하고 raw/run_record.json으로 수집한다.",
                "verdict": "status=ok 및 목표 VRAM/속도 충족 여부로 채택 가능성을 판정한다.",
                "variableRole": "관측 대상" if is_single else "조작 대상",
                "variableLabel": "실행 조합",
                "variableItems": labels,
                "controlled": controlled,
            }
        ],
        "metrics": [
            {"purposeId": "p1", "name": name, "reason": reason, "tone": tone}
            for name, reason, tone in metric_defs
        ],
        "results": [
            {
                "purposeId": "p1",
                "title": "실측 결과 요약",
                "table": {
                    "firstColHeader": "실행 조합",
                    "columns": [
                        {"label": name, "metricRef": name, "align": "right" if name != "Status" else "left"}
                        for name, _, _ in metric_defs
                    ],
                    "rows": rows,
                },
            }
        ],
        "limits": [{"purposeId": "p1", "items": limits_items}],
        "repro": [
            {
                "label": "원본 RAW 데이터 및 산출물",
                "text": "모든 수치는 아래 run_record.json에서 자동 집계되었습니다.",
                "links": repro_links,
            }
        ],
        "date": date_str or dt.date.today().isoformat(),
    }


def _set_html_title(html_text: str, title: str) -> str:
    escaped = html.escape(title, quote=False)
    updated, count = re.subn(
        r"<title>.*?</title>",
        lambda _: f"<title>{escaped}</title>",
        html_text,
        count=1,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if count:
        return updated
    if "</head>" in html_text:
        return html_text.replace("</head>", f"  <title>{escaped}</title>\n  </head>", 1)
    return html_text


def render_report_html(
    exp_dir: str | Path,
    *,
    design_template_dir: str | Path | None = None,
    out_path: str | Path | None = None,
    config_only: bool = False,
    title: str | None = None,
    purpose_text: str | None = None,
    date_str: str | None = None,
) -> tuple[Path, Path | None]:
    """Write report_config.json and optionally build standalone report.html via design_template."""
    exp_path = Path(exp_dir).resolve()
    config = build_unit_a_config(exp_path, title=title, purpose_text=purpose_text, date_str=date_str)
    config_path = exp_path / "report_config.json"
    config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if config_only:
        return config_path, None

    raw_tpl_dir = resolve_setting("DESIGN_TEMPLATE_DIR", explicit=design_template_dir)
    if not raw_tpl_dir:
        raise ValueError(
            "DESIGN_TEMPLATE_DIR is not configured. Pass --design-template-dir, "
            "set DESIGN_TEMPLATE_DIR in environment, or define it in local/.env."
        )
    tpl_dir = Path(raw_tpl_dir).resolve()
    export_script = tpl_dir / "scripts" / "export-html.mjs"
    if not export_script.is_file():
        raise FileNotFoundError(f"design_template export script not found: {export_script}")

    html_out = Path(out_path).resolve() if out_path else (exp_path / "report.html")
    subprocess.run(
        ["node", str(export_script), str(config_path), str(html_out)],
        cwd=str(tpl_dir),
        check=True,
    )
    if html_out.is_file():
        original = html_out.read_text(encoding="utf-8")
        patched = _set_html_title(original, config["title"])
        if patched != original:
            html_out.write_text(patched, encoding="utf-8")
    return config_path, html_out
