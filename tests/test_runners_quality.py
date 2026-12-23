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
        assert rec.execution_scope == "pipeline"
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


def test_comfyui_runner_error_oom_and_image_count_handling():
    wf = {"9": {"class_type": "SaveImage", "inputs": {}}}
    plan = comfyui.build_comfyui_plan(wf, "L4", engine=EngineInfo("comfyui", "0.3.0"))

    def oom_history(url, data=None, timeout=60.0):
        if url.endswith("/prompt"):
            return {"prompt_id": "pid-oom"}
        return {
            "pid-oom": {
                "outputs": {},
                "status": {
                    "status_str": "error",
                    "completed": False,
                    "messages": [
                        [
                            "execution_error",
                            {
                                "node_id": "3",
                                "node_type": "KSampler",
                                "exception_type": "OutOfMemoryError",
                                "exception_message": "CUDA out of memory. Tried to allocate 2.00 GiB",
                            },
                        ]
                    ],
                },
            }
        }

    with tempfile.TemporaryDirectory() as tmp:
        out_oom = Path(tmp) / "oom"
        rec_oom = run_comfyui_workflow(
            plan,
            "Comfy-Org/MOSS-Image",
            out_dir=out_oom,
            poll_interval_s=0.01,
            http_json_fn=oom_history,
        )
        assert rec_oom.status == "oom"
        assert rec_oom.error_message and "CUDA out of memory" in rec_oom.error_message
        assert rec_oom.metrics["output_image_count"] == 0
        assert "seconds_per_image" not in rec_oom.metrics
        assert RunRecord.load(out_oom / "run_record.json") == rec_oom

        # No-download multi-image run still counts images and divides seconds_per_image
        def two_img_history(url, data=None, timeout=60.0):
            if url.endswith("/prompt"):
                return {"prompt_id": "pid-2"}
            return {
                "pid-2": {
                    "outputs": {
                        "9": {
                            "images": [
                                {"filename": "a.png", "subfolder": "", "type": "output"},
                                {"filename": "b.png", "subfolder": "", "type": "output"},
                            ]
                        }
                    },
                    "status": {"status_str": "success", "completed": True, "messages": []},
                }
            }

        rec_nodl = run_comfyui_workflow(
            plan,
            "Comfy-Org/MOSS-Image",
            download_outputs=False,
            poll_interval_s=0.01,
            http_json_fn=two_img_history,
        )
        assert rec_nodl.status == "ok"
        assert rec_nodl.metrics["output_image_count"] == 2
        assert rec_nodl.artifacts == []
        expected_spi = round((rec_nodl.latency_ms / 1000.0) / 2, 3)
        assert rec_nodl.metrics["seconds_per_image"] == expected_spi

        # Zero-output completed run fails by default when require_outputs=True
        def zero_img_history(url, data=None, timeout=60.0):
            if url.endswith("/prompt"):
                return {"prompt_id": "pid-0"}
            return {
                "pid-0": {
                    "outputs": {},
                    "status": {"status_str": "success", "completed": True, "messages": []},
                }
            }

        rec_zero = run_comfyui_workflow(
            plan,
            "Comfy-Org/MOSS-Image",
            poll_interval_s=0.01,
            http_json_fn=zero_img_history,
        )
        assert rec_zero.status == "error"
        assert rec_zero.error_message == "ComfyUI workflow completed with 0 output images"
        assert rec_zero.execution_scope == "pipeline"
        assert rec_zero.metrics["output_image_count"] == 0
        assert "seconds_per_image" not in rec_zero.metrics

        rec_zero_allowed = run_comfyui_workflow(
            plan,
            "Comfy-Org/MOSS-Image",
            execution_scope="standalone",
            require_outputs=False,
            poll_interval_s=0.01,
            http_json_fn=zero_img_history,
        )
        assert rec_zero_allowed.status == "ok"
        assert rec_zero_allowed.execution_scope == "standalone"
        assert "seconds_per_image" not in rec_zero_allowed.metrics

        # Request timeout exception records error RunRecord instead of crashing
        def timeout_json(url, data=None, timeout=60.0):
            raise TimeoutError("server did not respond")

        out_err = Path(tmp) / "err"
        rec_err = run_comfyui_workflow(
            plan,
            "Comfy-Org/MOSS-Image",
            out_dir=out_err,
            poll_interval_s=0.01,
            http_json_fn=timeout_json,
        )
        assert rec_err.status == "error"
        assert rec_err.error_message and "TimeoutError" in rec_err.error_message
        assert RunRecord.load(out_err / "run_record.json") == rec_err


def test_http_runner_records_error_and_oom():
    reqs = [[{"role": "user", "content": "hi"}], [{"role": "user", "content": "bye"}]]

    def fail_timeout(url, model, messages, extra_body=None):
        raise TimeoutError("read timed out")

    def fail_oom(url, model, messages, extra_body=None):
        raise RuntimeError("torch.cuda.OutOfMemoryError: CUDA out of memory")

    with tempfile.TemporaryDirectory() as tmp:
        out_err = Path(tmp) / "err"
        rec_err, done_err = run_http_benchmark(
            "http://127.0.0.1:8000/v1",
            "Qwen/Qwen3.5-9B",
            "L4",
            reqs,
            engine=EngineInfo("vllm", "0.8.0"),
            concurrency=1,
            out_dir=out_err,
            complete_fn=fail_timeout,
        )
        assert rec_err.status == "error"
        assert done_err == []
        assert rec_err.error_message and "TimeoutError" in rec_err.error_message
        assert RunRecord.load(out_err / "run_record.json") == rec_err

        out_oom = Path(tmp) / "oom"
        rec_oom, done_oom = run_http_benchmark(
            "http://127.0.0.1:8000/v1",
            "Qwen/Qwen3.5-9B",
            "L4",
            reqs,
            engine=EngineInfo("vllm", "0.8.0"),
            concurrency=2,
            out_dir=out_oom,
            complete_fn=fail_oom,
        )
        assert rec_oom.status == "oom"
        assert done_oom == []
        assert rec_oom.error_message and "OutOfMemoryError" in rec_oom.error_message
        assert RunRecord.load(out_oom / "run_record.json") == rec_oom
