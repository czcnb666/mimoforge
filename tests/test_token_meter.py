from mimoforge.token_meter import estimate_io, estimate_tokens

def test_estimate_tokens_positive():
    assert estimate_tokens("hello world") >= 1

def test_estimate_io_total():
    usage = estimate_io("hello", "world")
    assert usage.total_tokens == usage.input_tokens + usage.output_tokens
