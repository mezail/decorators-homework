import time
from functools import wraps

import pytest


def warn_if_slow(limit_time):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                start = time.perf_counter()
                result = func(*args, **kwargs)
            finally:
                result_time = time.perf_counter() - start
                if result_time > limit_time:
                    print(f'[WARN] the function {func.__name__} took longer to complete than it was set', result_time)
            return result
        return wrapper
    return decorator

@warn_if_slow(0.5)
def process():
    time.sleep(0.7)
    return "Done"

def test_fast_call_does_not_warn(capsys):
    @warn_if_slow(1)
    def fast_func():
        return "Done"
    assert fast_func() == "Done"
    assert capsys.readouterr().out == ""


def test_slow_call_warns(capsys):
    @warn_if_slow(0.2)
    def slow_func():
        time.sleep(0.7)
        return "Done"
    assert slow_func() == "Done"
    text = capsys.readouterr().out
    result = text.split("set")
    assert float(result[1]) > 0.2
    assert f'[WARN] the function {slow_func.__name__} took longer to complete than it was set' in text

def test_slow_call_warns_on_exception(capsys):
    @warn_if_slow(0.2)
    def slow_func():
        time.sleep(0.7)
        raise ValueError
    with pytest.raises(ValueError):
        slow_func()
    text = capsys.readouterr().out
    result = text.split("set")
    assert float(result[1]) > 0.2
    assert f'[WARN] the function {slow_func.__name__} took longer to complete than it was set' in text