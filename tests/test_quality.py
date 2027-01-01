"""Offline tests for quality evaluators (caption JSON + math grading)."""

from __future__ import annotations

from optimization_record.quality import extract_boxed, grade_math_answer, validate_caption

GOOD_CAPTION = (
    '{"id":"x","summary":{"cast":"One woman, solo.","style":"Photograph."},'
    '"characters":[{"head":"Black hair."}]}'
)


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
