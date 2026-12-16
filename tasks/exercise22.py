import pytest

def limit_calls(limit):
    if limit <= 0:
        raise ValueError('Limit must be positive')
    def decorator(func):
        count = 0
        def wrapper(*args, **kwargs):
            nonlocal count
            count += 1
            if count > limit:
                raise RuntimeError()
            return func(*args, **kwargs)
        return wrapper
    return decorator

@limit_calls(2)
def send_request():
    return "Success"

def test_allows_calls_within_limit():
    assert send_request() == "Success"

def test_rejects_calls_after_limit():
    @limit_calls(2)
    def hello():
        return "hello"

    hello()
    hello()
    with pytest.raises(RuntimeError):
        hello()

def test_rejects_zero_limit():
    with pytest.raises(ValueError):
        @limit_calls(0)
        def hello():
            pass

def test_rejects_negative_limit():
    with pytest.raises(ValueError):
        @limit_calls(-1)
        def hello():
            pass

def test_failed_call_counts_toward_limit():
    with pytest.raises(TypeError):
        @limit_calls(1)
        def hello():
            raise TypeError()
        hello()
    with pytest.raises(RuntimeError):
        hello()