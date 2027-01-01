"""3-Stage Math Runner (No-Tool / Calc / Numerical) with streaming, strict tool sandboxing, and atomic checkpoints."""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

from openai import OpenAI

MAX_TURNS = 12
PY_TIMEOUT = 30
MAX_OUT_CHARS = 6000
NET_BLOCK = re.compile(r"\b(urllib|requests|httpx|socket|http\.client|subprocess|os\.system|os\.popen|shutil)\b")

CALC_FORBIDDEN = re.compile(
    r"\b(solve|nsolve|linsolve|nonlinsolve|diophantine|integrate|summation|product|limit|dsolve|rsolve|series|z3|numpy|scipy)\b"
)
NUMERICAL_FORBIDDEN = re.compile(r"\b(z3|cvxpy|ortools|sympy\.solvers|dsolve|rsolve)\b")

SYSTEM_PROMPTS = {
    "no_tool": (
        "You are an expert mathematician. Solve the problem rigorously from first principles in English only. "
        "Provide a complete, self-contained proof. For compute-and-prove problems, clearly state the final answer "
        "inside \\boxed{...} and prove both correctness and completeness/optimality."
    ),
    "calc": (
        "You are an expert mathematician with access to a basic calculation & algebraic simplification tool (`run_calc`). "
        "You may use Python arithmetic, `math`, `fractions`, and basic SymPy algebraic manipulation (`symbols`, `Rational`, "
        "`sqrt`, `expand`, `factor`, `simplify`, `together`, `apart`, `cancel`, `subs`, `collect`, `Matrix`, `binomial`, `factorial`). "
        "Automatic solvers (`solve`, `integrate`, `summation`, `limit`, `dsolve`) and numerical libraries (`numpy`, `scipy`, `z3`) are blocked. "
        "Write your complete, rigorous final proof in English only (computation never substitutes for proof). "
        "Put the final answer inside \\boxed{...} when applicable."
    ),
    "numerical": (
        "You are an expert mathematician with access to a numerical analysis & exploration tool (`run_numerical`, "
        "with `math`, `fractions`, `itertools`, `random`, `numpy`, and `scipy` available; SMT solvers like `z3` are blocked). "
        "Use it to test small cases, search for counterexamples, run numerical experiments, or check conjectures, "
        "then write a complete, rigorous mathematical proof in English only (numerical checks alone do not constitute a proof). "
        "Put the final answer inside \\boxed{...} when applicable."
    ),
}

TOOLS_BY_STAGE = {
    "no_tool": None,
    "calc": [
        {
            "type": "function",
            "function": {
                "name": "run_calc",
                "description": (
                    "Run offline Python 3 basic arithmetic and SymPy algebraic simplification "
                    "(expand, factor, simplify, subs, Matrix, Rational). Print outputs you want to inspect."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {"code": {"type": "string", "description": "Python 3 code"}},
                    "required": ["code"],
                },
            },
        }
    ],
    "numerical": [
        {
            "type": "function",
            "function": {
                "name": "run_numerical",
                "description": (
                    "Run offline Python 3 numerical experiments, small-case search, simulations, or optimization "
                    "using math, fractions, itertools, random, numpy, and scipy. Print outputs you want to inspect."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {"code": {"type": "string", "description": "Python 3 code"}},
                    "required": ["code"],
                },
            },
        }
    ],
}

CALC_PRELUDE = """
import math, fractions
from fractions import Fraction
import sympy as sp
from sympy import Symbol, symbols, Rational, sqrt, expand, factor, simplify, together, apart, cancel, collect, Matrix, binomial, factorial, gcd, lcm, Poly
# Block auto-solvers on sympy module
for _bad in ("solve", "nsolve", "linsolve", "nonlinsolve", "diophantine", "integrate", "summation", "limit", "dsolve", "rsolve"):
    if hasattr(sp, _bad):
        delattr(sp, _bad)
"""

NUMERICAL_PRELUDE = """
import math, fractions, itertools, random
import numpy as np
import scipy
import scipy.optimize
import scipy.linalg
"""


def exec_sandboxed(stage: str, code: str) -> str:
    if NET_BLOCK.search(code):
        return "(blocked: network/system access is not permitted)"
    if stage == "calc" and CALC_FORBIDDEN.search(code):
        return "(blocked in calc stage: auto-solvers and numerical/SMT libraries are not permitted in Stage 2)"
    if stage == "numerical" and NUMERICAL_FORBIDDEN.search(code):
        return "(blocked in numerical stage: SMT solvers like z3 are not permitted in Stage 3)"

    prelude = CALC_PRELUDE if stage == "calc" else NUMERICAL_PRELUDE
    full_code = prelude + "\n" + code
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "prog.py"
        script.write_text(full_code, encoding="utf-8")
        try:
            proc = subprocess.run(
                [sys.executable, "-I", "-B", str(script)],
                capture_output=True,
                text=True,
                timeout=PY_TIMEOUT,
            )
            out = (proc.stdout or "") + (("\n[stderr]\n" + proc.stderr) if proc.stderr else "")
            out = out.strip() or f"(exit code {proc.returncode}, no output)"
        except subprocess.TimeoutExpired:
            out = f"(timed out after {PY_TIMEOUT}s)"
        except Exception as exc:
            out = f"(execution error: {exc})"
    return out[:MAX_OUT_CHARS]


def stream_chat(client: OpenAI, **kwargs) -> dict:
    t0 = time.perf_counter()
    content_parts: list[str] = []
    reasoning_parts: list[str] = []
    tool_calls_map: dict[int, dict] = {}
    finish_reason = None
    usage = {}

    stream = client.chat.completions.create(stream=True, stream_options={"include_usage": True}, **kwargs)
    for chunk in stream:
        if chunk.usage:
            usage = chunk.usage.model_dump()
        if not chunk.choices:
            continue
        ch = chunk.choices[0]
        if ch.finish_reason:
            finish_reason = ch.finish_reason
        delta = ch.delta
        if delta is None:
            continue
        rc = getattr(delta, "reasoning_content", None) or getattr(delta, "reasoning", None)
        if rc:
            reasoning_parts.append(rc)
        if delta.content:
            content_parts.append(delta.content)
        if delta.tool_calls:
            for tc in delta.tool_calls:
                idx = tc.index
                cur = tool_calls_map.setdefault(
                    idx, {"id": tc.id or f"call_{idx}", "type": "function", "function": {"name": "", "arguments": ""}}
                )
                if tc.id:
                    cur["id"] = tc.id
                if tc.function:
                    if tc.function.name:
                        cur["function"]["name"] += tc.function.name
                    if tc.function.arguments:
                        cur["function"]["arguments"] += tc.function.arguments

    return {
        "content": "".join(content_parts),
        "reasoning": "".join(reasoning_parts),
        "tool_calls": [tool_calls_map[i] for i in sorted(tool_calls_map)],
        "finish_reason": finish_reason,
        "usage": usage,
        "seconds": round(time.perf_counter() - t0, 2),
    }


def extract_boxed(text: str) -> str | None:
    idx = text.rfind("\\boxed{")
    if idx == -1:
        return None
    depth = 0
    start = idx + len("\\boxed{")
    for pos in range(start, len(text)):
        if text[pos] == "{":
            depth += 1
        elif text[pos] == "}":
            if depth == 0:
                return text[start:pos].strip()
            depth -= 1
    return None


def solve_one(client: OpenAI, model: str, stage: str, item: dict, log_dir: Path, seed: int) -> dict:
    messages: list[dict] = [
        {"role": "system", "content": SYSTEM_PROMPTS[stage]},
        {"role": "user", "content": f"Problem ({item['title']}):\n\n{item['statement']}"},
    ]
    tools = TOOLS_BY_STAGE[stage]
    t0 = time.perf_counter()
    tool_calls_log: list[dict] = []
    total_usage = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    final_text = ""
    final_reasoning = ""
    finish_reason = None
    turn_log_path = log_dir / f"{item['id']}_{stage}.jsonl"
    max_turns = 1 if stage == "no_tool" else MAX_TURNS

    for turn in range(1, max_turns + 1):
        is_last = turn == max_turns
        kwargs: dict = dict(model=model, messages=messages, seed=seed)
        if tools:
            kwargs["tools"] = tools
            kwargs["tool_choice"] = "none" if is_last else "auto"
            if is_last and tool_calls_log:
                messages.append(
                    {
                        "role": "user",
                        "content": "You have reached the final turn. Do not call any more tools. Write your complete final English proof and final answer now.",
                    }
                )
        try:
            res = stream_chat(client, **kwargs)
        except Exception as exc:
            finish_reason = f"error:{type(exc).__name__}"
            final_text = f"(API error on turn {turn}: {exc})"
            with turn_log_path.open("a", encoding="utf-8") as lf:
                lf.write(json.dumps({"turn": turn, "error": str(exc)}, ensure_ascii=False) + "\n")
            break

        usage = res.get("usage") or {}
        for k in total_usage:
            total_usage[k] += int(usage.get(k) or 0)
        finish_reason = res["finish_reason"]
        tcalls = res["tool_calls"]
        with turn_log_path.open("a", encoding="utf-8") as lf:
            lf.write(
                json.dumps(
                    {
                        "turn": turn,
                        "finish_reason": finish_reason,
                        "seconds": res["seconds"],
                        "usage": usage,
                        "tool_calls_n": len(tcalls),
                        "content_len": len(res["content"]),
                        "reasoning_len": len(res["reasoning"]),
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )

        if not tcalls or not tools:
            final_text = res["content"]
            final_reasoning = res["reasoning"]
            break

        messages.append({"role": "assistant", "content": res["content"] or None, "tool_calls": tcalls})
        for tc in tcalls:
            raw_args = (tc.get("function") or {}).get("arguments") or "{}"
            try:
                code = json.loads(raw_args).get("code", "")
            except json.JSONDecodeError:
                code = raw_args
            out = exec_sandboxed(stage, code)
            tool_calls_log.append({"turn": turn, "code": code, "output": out})
            messages.append({"role": "tool", "tool_call_id": tc["id"], "content": out})

    row = {
        "id": item["id"],
        "exam": item["exam"],
        "title": item["title"],
        "stage": stage,
        "seed": seed,
        "seconds": round(time.perf_counter() - t0, 2),
        "turns": len(tool_calls_log) + 1,
        "tool_calls_count": len(tool_calls_log),
        "tool_calls": tool_calls_log,
        "boxed": extract_boxed(final_text),
        "finish_reason": finish_reason,
        "usage": total_usage,
        "response": final_text,
        "reasoning_len": len(final_reasoning),
    }
    print(
        f"  DONE [{stage}] {item['id']} finish={finish_reason} calls={len(tool_calls_log)} "
        f"tok={total_usage['completion_tokens']} sec={row['seconds']}s boxed={row['boxed']!r}",
        flush=True,
    )
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--exam", required=True, choices=["01_kmc", "02_kmo_2nd_high", "03_imo_2026", "all"])
    ap.add_argument("--stages", default="no_tool,calc,numerical")
    ap.add_argument("--ids", default="", help="Optional comma-separated problem IDs (e.g. for spot-check)")
    ap.add_argument("--model", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--base-url", default="http://127.0.0.1:8000/v1")
    ap.add_argument("--concurrency", type=int, default=8)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out-dir", type=Path, required=True)
    args = ap.parse_args()

    all_items = json.loads(args.manifest.read_text(encoding="utf-8"))
    items = all_items if args.exam == "all" else [x for x in all_items if x["exam"] == args.exam]
    if args.ids.strip():
        wanted = {x.strip() for x in args.ids.split(",") if x.strip()}
        items = [x for x in items if x["id"] in wanted]
    stages = [s.strip() for s in args.stages.split(",") if s.strip()]

    client = OpenAI(api_key="EMPTY", base_url=args.base_url, timeout=1800.0, max_retries=0)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    log_dir = args.out_dir / "turn_logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    for stage in stages:
        out_path = args.out_dir / f"{args.tag}_{args.exam}_{stage}.json"
        existing: dict[str, dict] = {}
        if out_path.is_file():
            prev = json.loads(out_path.read_text(encoding="utf-8"))
            existing = {r["id"]: r for r in prev.get("results", []) if not str(r.get("finish_reason", "")).startswith("error:")}
        todo = [x for x in items if x["id"] not in existing]
        print(f"\n=== START {args.tag} | {args.exam} | {stage} (todo={len(todo)}, cached={len(existing)}, conc={args.concurrency}) ===", flush=True)
        lock = threading.Lock()
        results_map = dict(existing)

        def _save():
            ordered = [results_map[x["id"]] for x in items if x["id"] in results_map]
            payload = {
                "tag": args.tag,
                "model": args.model,
                "exam": args.exam,
                "stage": stage,
                "seed": args.seed,
                "concurrency": args.concurrency,
                "completed": len(ordered),
                "total": len(items),
                "results": ordered,
            }
            tmp = out_path.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
            tmp.replace(out_path)

        def _worker(it):
            row = solve_one(client, args.model, stage, it, log_dir, args.seed)
            with lock:
                results_map[it["id"]] = row
                _save()
            return row

        if todo:
            with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as pool:
                list(pool.map(_worker, todo))
        else:
            _save()
        print(f"=== COMPLETE {args.tag} | {args.exam} | {stage} -> {out_path} ===", flush=True)


if __name__ == "__main__":
    main()
