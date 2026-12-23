"""Offline tests for http_server runner, comfyui runner, and quality evaluators."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

from optimization_record import EngineInfo, RunRecord
from optimization_record.backends import comfyui
from optimization_record.quality import extract_boxed, grade_math_answer, validate_caption
from optimization_record.runners import run_comfyui_workflow, run_http_benchmark
from optimization_record.runners.http_server import ChatResult

GOOD_CAPTION = (
    '{"id":"x","summary":{"cast":"One woman, solo.","style":"Photograph."},'
    '"characters":[{"head":"Black hair."}]}'
)


def test_http_runner_concurrency_and_checkpoint():
    calls = []

    def fake_complete(url, model, messages, extra_body=None):
        idx = int(messages[0]["content"])
        calls.append(idx)
        return ChatResult(
            content=rf"\boxed{{{idx}}}",
            elapsed_ms=25.0,
            prompt_tokens=10,
            completion_tokens=20,
            reasoning_tokens=12,
            finish_reason="stop",
        )

    reqs = [[{"role": "user", "content": str(i)}] for i in range(4)]
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "r01"
        rec, results = run_http_benchmark(
            "http://127.0.0.1:8000/v1",
            "Qwen3.5-9B",
            "L4",
            reqs,
            engine=EngineInfo("vllm", "0.8.0"),
            concurrency=2,
            run_id="r01",
            out_dir=out,
            complete_fn=fake_complete,
        )
        assert len(results) == 4
        assert sorted(calls) == [0, 1, 2, 3]
        assert rec.input_tokens == 40
        assert rec.output_tokens == 80
        assert rec.reasoning_tokens == 48
        assert rec.batch_size == 2
        assert (out / "responses.json").is_file()
        assert RunRecord.load(out / "run_record.json") == rec


def test_comfyui_runner_and_artifacts():
    wf = {"9": {"class_type": "SaveImage", "inputs": {}}}
    plan = comfyui.build_comfyui_plan(wf, "L4", engine=EngineInfo("comfyui", "0.3.0"))
    polls = {"count": 0}

    def fake_json(url, data=None, timeout=60.0):
        if url.endswith("/prompt"):
            return {"prompt_id": "pid-123"}
        polls["count"] += 1
        if polls["count"] == 1:
            return {}
        return {
            "pid-123": {
                "outputs": {
                    "9": {"images": [{"filename": "out.png", "subfolder": "", "type": "output"}]}
                }
            }
        }

    def fake_bytes(url, timeout=60.0):
        assert "filename=out.png" in url
        return b"\x89PNG\r\n\x1a\nfake"

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "r01_comfy"
        rec = run_comfyui_workflow(
            plan,
            "Comfy-Org/MOSS-Image",
            out_dir=out,
            run_id="r01_comfy",
            poll_interval_s=0.01,
            http_json_fn=fake_json,
            http_bytes_fn=fake_bytes,
        )
        assert rec.backend_type == "comfyui"
        assert rec.metrics["output_image_count"] == 1
        assert len(rec.artifacts) == 1
        assert (out / rec.artifacts[0].path).read_bytes().startswith(b"\x89PNG")
        assert (out / "plan.json").is_file()
        assert RunRecord.load(out / "run_record.json") == rec


def test_quality_caption_and_math():
    good = validate_caption(GOOD_CAPTION)
    assert good["json_ok"] and good["schema_ok"] and good["score"] == 100

    bad = validate_caption('{"summary":{"scene":"Alice, 1.2::masterpiece::"},"characters":[{"name":"Alice"}]}')
    assert not bad["schema_ok"]
    assert "quality_tag" in bad["violations"]
    assert "weight_syntax" in bad["violations"]

    refusal = validate_caption("I'm sorry, I cannot assist with that.")
    assert refusal["refusal"] and refusal["score"] == 0

    assert extract_boxed(r"step \boxed{2}, final \boxed{\frac{1}{2}}") == r"\frac{1}{2}"
    assert extract_boxed(r"\boxed{unclosed") is None
    assert grade_math_answer("②", "choice", 2) is True
    assert grade_math_answer("Choice B", "choice", 2) is True
    assert grade_math_answer("0042", "numeric", 42) is True
    assert grade_math_answer("12", "numeric", 42) is False
    assert grade_math_answer(None, "proof", "ref") is None
