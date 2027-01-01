"""Q0 Functional Gate & Performance Profiler for Qwen4 / Muse-Glimmer-1.5 on vLLM.

Tests:
  1. Q0-Math: 3 consecutive English math prompts (no max_tokens cap, streaming)
  2. Q0-Tool: 5 consecutive tool-call round trips (calc -> tool result -> final answer)
  3. Q0-MM/JSON: Image input + strict JSON schema (required fields, types, enum)
  4. Q0-Perf: Concurrency ramp (1 -> 2 -> 4 -> 8) + nvidia-smi VRAM & throughput
"""
from __future__ import annotations

import argparse
import base64
import concurrent.futures
import json
import subprocess
import time
from pathlib import Path

from openai import OpenAI

MATH_PROMPTS = [
    "Prove in English that there are infinitely many primes congruent to 3 modulo 4. End with \\boxed{proved}.",
    "Find all positive integers n such that n^2 + 3n + 1 is a perfect square. Answer in English and end with \\boxed{...}.",
    "Let a, b, c > 0 with a + b + c = 3. Prove in English that a/(b+c) + b/(c+a) + c/(a+b) >= 3/2. End with \\boxed{proved}.",
]

TOOL_DEF = [
    {
        "type": "function",
        "function": {
            "name": "calc",
            "description": "Evaluate a basic arithmetic expression (e.g. '17 * 29 + 13').",
            "parameters": {
                "type": "object",
                "properties": {
                    "expr": {"type": "string", "description": "Arithmetic expression"}
                },
                "required": ["expr"],
            },
        },
    }
]

TOOL_CASES = [
    ("Compute 137 * 289 + 41 using the calc tool and reply with the exact integer.", 137 * 289 + 41),
    ("Compute 997 * 1009 using the calc tool and reply with the exact integer.", 997 * 1009),
    ("Compute 2**15 + 3**9 using the calc tool and reply with the exact integer.", 2**15 + 3**9),
    ("Compute 4567 * 89 - 123 using the calc tool and reply with the exact integer.", 4567 * 89 - 123),
    ("Compute 12345 + 67890 * 2 using the calc tool and reply with the exact integer.", 12345 + 67890 * 2),
]

JSON_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "q0_mm_check",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "subject": {"type": "string"},
                "dominant_color": {"type": "string", "enum": ["red", "green", "blue", "other"]},
                "shape_count": {"type": "integer"},
            },
            "required": ["subject", "dominant_color", "shape_count"],
            "additionalProperties": False,
        },
    },
}


def make_test_png_b64() -> str:
    """Create a 128x128 solid blue PNG with a centered red square (no external file needed)."""
    import io
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (128, 128), (30, 80, 220))
    draw = ImageDraw.Draw(img)
    draw.rectangle([40, 40, 88, 88], fill=(220, 40, 40))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode("ascii")


def gpu_snapshot() -> dict:
    try:
        out = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=name,memory.used,memory.total,utilization.gpu,power.draw",
                "--format=csv,noheader,nounits",
            ],
            text=True,
        ).strip()
        parts = [p.strip() for p in out.split(",")]
        return {
            "gpu_name": parts[0],
            "vram_used_mib": int(float(parts[1])),
            "vram_total_mib": int(float(parts[2])),
            "gpu_util_pct": int(float(parts[3])),
            "power_w": float(parts[4]),
        }
    except Exception as e:
        return {"error": str(e)}


def stream_chat(client: OpenAI, **kwargs) -> dict:
    t0 = time.perf_counter()
    t_first = None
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
            if t_first is None:
                t_first = time.perf_counter()
            reasoning_parts.append(rc)
        if delta.content:
            if t_first is None:
                t_first = time.perf_counter()
            content_parts.append(delta.content)
        if delta.tool_calls:
            if t_first is None:
                t_first = time.perf_counter()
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

    elapsed = time.perf_counter() - t0
    ttft = (t_first - t0) if t_first else elapsed
    comp_tok = int(usage.get("completion_tokens") or 0)
    decode_s = max(elapsed - ttft, 1e-6)
    tok_s = round(comp_tok / decode_s, 1) if comp_tok > 0 else 0.0
    tcalls = [tool_calls_map[i] for i in sorted(tool_calls_map)]
    return {
        "content": "".join(content_parts),
        "reasoning_len": len("".join(reasoning_parts)),
        "tool_calls": tcalls,
        "finish_reason": finish_reason,
        "usage": usage,
        "seconds": round(elapsed, 2),
        "ttft": round(ttft, 2),
        "decode_tok_s": tok_s,
    }


def run_q0_math(client: OpenAI, model: str) -> dict:
    rows = []
    for i, p in enumerate(MATH_PROMPTS, 1):
        res = stream_chat(
            client,
            model=model,
            messages=[
                {"role": "system", "content": "You are a mathematician. Solve rigorously in English only."},
                {"role": "user", "content": p},
            ],
        )
        ok = res["finish_reason"] == "stop" and len(res["content"].strip()) > 20
        rows.append(
            {
                "idx": i,
                "ok": ok,
                "finish_reason": res["finish_reason"],
                "completion_tokens": (res["usage"] or {}).get("completion_tokens", 0),
                "seconds": res["seconds"],
                "decode_tok_s": res["decode_tok_s"],
            }
        )
        print(f"  [Q0-Math {i}/3] ok={ok} finish={res['finish_reason']} tok={rows[-1]['completion_tokens']} {res['decode_tok_s']} tok/s ({res['seconds']}s)", flush=True)
    passed = all(r["ok"] for r in rows)
    avg_tok_s = round(sum(r["decode_tok_s"] for r in rows) / len(rows), 1)
    return {"pass": passed, "avg_decode_tok_s": avg_tok_s, "runs": rows}


def safe_eval_arith(expr: str) -> str:
    import ast, operator

    ops = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
    }

    def _ev(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in ops:
            return ops[type(node.op)](_ev(node.left), _ev(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
            return ops[type(node.op)](_ev(node.operand))
        raise ValueError(f"Unsupported expr: {expr}")

    return str(_ev(ast.parse(expr, mode="eval").body))


def run_q0_tool(client: OpenAI, model: str) -> dict:
    rows = []
    for i, (prompt, expected) in enumerate(TOOL_CASES, 1):
        msgs = [
            {"role": "system", "content": "Always call the calc tool to compute arithmetic before answering."},
            {"role": "user", "content": prompt},
        ]
        try:
            r1 = stream_chat(client, model=model, messages=msgs, tools=TOOL_DEF, tool_choice="auto")
            tcalls = r1["tool_calls"]
            if not tcalls:
                rows.append({"idx": i, "ok": False, "error": "no tool_call emitted", "finish": r1["finish_reason"]})
                print(f"  [Q0-Tool {i}/5] FAIL: no tool_call emitted", flush=True)
                continue
            msgs.append({"role": "assistant", "content": r1["content"] or None, "tool_calls": tcalls})
            for tc in tcalls:
                expr = json.loads(tc["function"]["arguments"]).get("expr", "")
                val = safe_eval_arith(expr)
                msgs.append({"role": "tool", "tool_call_id": tc["id"], "content": val})
            r2 = stream_chat(client, model=model, messages=msgs, tools=TOOL_DEF, tool_choice="none")
            ok = r2["finish_reason"] == "stop" and str(expected) in r2["content"].replace(",", "")
            rows.append({"idx": i, "ok": ok, "finish": r2["finish_reason"], "answer_snippet": r2["content"][:80]})
            print(f"  [Q0-Tool {i}/5] ok={ok} expected={expected} reply={r2['content'][:50]!r}", flush=True)
        except Exception as e:
            rows.append({"idx": i, "ok": False, "error": str(e)[:200]})
            print(f"  [Q0-Tool {i}/5] ERR: {e}", flush=True)
    return {"pass": all(r["ok"] for r in rows), "passed_count": sum(r["ok"] for r in rows), "runs": rows}


def run_q0_mm_json(client: OpenAI, model: str) -> dict:
    b64 = make_test_png_b64()
    msgs = [
        {"role": "system", "content": "Respond strictly with JSON matching the schema."},
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Identify the image subject, dominant_color (red/green/blue/other), and shape_count."},
                {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}},
            ],
        },
    ]
    try:
        res = stream_chat(client, model=model, messages=msgs, response_format=JSON_SCHEMA)
        raw = res["content"].strip()
        obj = json.loads(raw)
        valid_keys = set(obj.keys()) == {"subject", "dominant_color", "shape_count"}
        valid_types = (
            isinstance(obj.get("subject"), str)
            and obj.get("dominant_color") in {"red", "green", "blue", "other"}
            and isinstance(obj.get("shape_count"), int)
        )
        ok = res["finish_reason"] == "stop" and valid_keys and valid_types
        print(f"  [Q0-MM/JSON] ok={ok} parsed={obj}", flush=True)
        return {"pass": ok, "parsed": obj, "raw": raw[:300], "finish_reason": res["finish_reason"]}
    except Exception as e:
        print(f"  [Q0-MM/JSON] FAIL: {e}", flush=True)
        return {"pass": False, "error": str(e)[:300]}


def run_q0_perf(client: OpenAI, model: str, levels: list[int]) -> dict:
    prompt = "Compute the sum of squares from 1 to 20 step by step in English and end with \\boxed{2870}."
    results = []
    max_ok = 0
    for conc in levels:
        t0 = time.perf_counter()
        try:
            def _one(_):
                return stream_chat(client, model=model, messages=[{"role": "user", "content": prompt}])

            with concurrent.futures.ThreadPoolExecutor(max_workers=conc) as pool:
                outs = list(pool.map(_one, range(conc)))
            wall = time.perf_counter() - t0
            tot_tok = sum(int((o["usage"] or {}).get("completion_tokens") or 0) for o in outs)
            agg_tok_s = round(tot_tok / max(wall, 1e-6), 1)
            ok = all(o["finish_reason"] == "stop" for o in outs)
            snap = gpu_snapshot()
            results.append({"concurrency": conc, "ok": ok, "wall_s": round(wall, 2), "total_tokens": tot_tok, "agg_tok_s": agg_tok_s, "gpu": snap})
            print(f"  [Q0-Perf conc={conc}] ok={ok} agg={agg_tok_s} tok/s wall={wall:.2f}s vram={snap.get('vram_used_mib')}/{snap.get('vram_total_mib')} MiB", flush=True)
            if ok:
                max_ok = conc
            else:
                break
        except Exception as e:
            results.append({"concurrency": conc, "ok": False, "error": str(e)[:200]})
            print(f"  [Q0-Perf conc={conc}] ERR: {e}", flush=True)
            break
    return {"pass": max_ok >= 1, "max_stable_concurrency": max_ok, "levels": results}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default="http://127.0.0.1:8000/v1")
    ap.add_argument("--model", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--concurrency-levels", default="1,2,4,8")
    args = ap.parse_args()

    client = OpenAI(
        api_key="EMPTY",
        base_url=args.base_url,
        timeout=600.0,
        max_retries=0,
    )
    levels = [int(x) for x in args.concurrency_levels.split(",") if x.strip()]
    print(f"=== Q0 Gate Start: {args.tag} ({args.model}) ===", flush=True)
    snap0 = gpu_snapshot()
    q_math = run_q0_math(client, args.model)
    q_tool = run_q0_tool(client, args.model)
    q_mm = run_q0_mm_json(client, args.model)
    q_perf = run_q0_perf(client, args.model, levels)

    report = {
        "tag": args.tag,
        "model": args.model,
        "gpu_initial": snap0,
        "q0_math": q_math,
        "q0_tool": q_tool,
        "q0_mm_json": q_mm,
        "q0_perf": q_perf,
        "gating_decision": {
            "allow_q1_no_tool": q_math["pass"] and q_perf["pass"],
            "allow_q1_tools": q_math["pass"] and q_tool["pass"] and q_perf["pass"],
            "allow_q2_img50": q_mm["pass"] and q_perf["pass"],
            "allow_q2_video_manga": q_perf["pass"],
            "recommended_concurrency": q_perf["max_stable_concurrency"],
        },
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.out.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(args.out)
    print("=== Q0 Gate Complete ===", flush=True)
    print(json.dumps(report["gating_decision"], indent=2), flush=True)


if __name__ == "__main__":
    main()
