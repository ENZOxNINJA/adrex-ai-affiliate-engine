"""OpenAI-backed product research for ADREX.

The module keeps API access behind a small interface so the rest of the engine can
remain provider-agnostic and testable. The API key is read from the environment.
"""

from __future__ import annotations

import json
import os
from dataclasses import asdict
from typing import Any

from .models import Product


RESEARCH_SYSTEM_PROMPT = """You are ADREX-RESEARCH, an affiliate product research assistant.
Return only valid JSON matching the requested schema.
Never invent product specifications, reviews, prices, guarantees, certifications,
or personal experiences. If evidence is missing, use \"UNKNOWN\" and add a research
question. Separate supplied facts from analysis. Do not make medical, financial,
or other high-stakes claims."""


def build_research_prompt(product: Product) -> str:
    payload = asdict(product)
    return f"""Analyze this affiliate product candidate using only the supplied information.

PRODUCT DATA:
{json.dumps(payload, ensure_ascii=False, indent=2)}

Return this JSON object:
{{
  "summary": "short neutral summary",
  "verified_features": ["facts supported by supplied data, otherwise UNKNOWN"],
  "target_audience": ["likely audiences; label inference when appropriate"],
  "problems_solved": ["problems the product appears designed to address"],
  "use_cases": ["reasonable use cases"],
  "limitations": ["known or clearly stated limitations; otherwise UNKNOWN"],
  "research_questions": ["facts that still need verification"],
  "content_angles": ["original short-form content angles"],
  "claims_to_avoid": ["unsupported or risky claims"],
  "confidence": 0.0
}}
"""


def generate_product_brief(product: Product, *, api_key: str | None = None,
                            model: str | None = None) -> dict[str, Any]:
    """Generate a structured research brief with the OpenAI Responses API.

    The dependency is imported lazily so scoring/tests do not require the OpenAI
    package. Credentials are never stored in the repository.
    """
    key = api_key or os.getenv("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY is required to run AI research")

    try:
        from openai import OpenAI
    except ImportError as exc:
        raise RuntimeError("Install the optional OpenAI dependency to use research") from exc

    client = OpenAI(api_key=key)
    response = client.responses.create(
        model=model or os.getenv("OPENAI_MODEL") or "gpt-5.6-mini",
        instructions=RESEARCH_SYSTEM_PROMPT,
        input=build_research_prompt(product),
    )

    text = response.output_text.strip()
    try:
        brief = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError("OpenAI research response was not valid JSON") from exc

    required = {
        "summary", "verified_features", "target_audience", "problems_solved",
        "use_cases", "limitations", "research_questions", "content_angles",
        "claims_to_avoid", "confidence",
    }
    missing = required.difference(brief)
    if missing:
        raise ValueError(f"Research response missing fields: {sorted(missing)}")

    return brief
