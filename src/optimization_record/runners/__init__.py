"""Backend execution runners that capture HardwareProbe metrics into RunRecord."""

from .comfyui import run_comfyui_workflow
from .http_server import run_http_benchmark, send_chat_completion

__all__ = ["run_comfyui_workflow", "run_http_benchmark", "send_chat_completion"]
