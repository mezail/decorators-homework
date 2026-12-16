import time

import pytest


def measure_time(func):
    def wrapper(*args, **kwargs):
        try:
            start = time.perf_counter()
            result = func(*args, **kwargs)
        finally:
            print(time.perf_counter() - start)
        return result
    return wrapper


@measure_time
def slow_operation():
    time.sleep(0.2)
    return "Done"

def test_returns_result_and_prints_duration(capsys):
    assert slow_operation() == "Done"
    captured = capsys.readouterr()
    assert float(captured.out) > 0

def test_prints_duration_on_exception(capsys):
    @measure_time
    def check():
        time.sleep(0.2)
        raise ValueError
    with pytest.raises(ValueError):
        check()
    captured = capsys.readouterr()
    assert float(captured.out) > 0
