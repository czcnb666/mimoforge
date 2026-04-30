from __future__ import annotations
from dataclasses import dataclass

@dataclass
class TokenEstimate:
    input_tokens: int
    output_tokens: int
    total_tokens: int

def estimate_tokens(text: str) -> int:
    """Rough, model-agnostic token estimate."""
    if not text:
        return 0
    return max(1, len(text) // 4)

def estimate_io(input_text: str, output_text: str) -> TokenEstimate:
    input_tokens = estimate_tokens(input_text)
    output_tokens = estimate_tokens(output_text)
    return TokenEstimate(input_tokens, output_tokens, input_tokens + output_tokens)
