import time

import pytest


class CallStatistics:
    def __init__(self, func):
        self.total_calls = 0
        self.successful_calls = 0
        self.failed_calls = 0
        self.func = func
        self.general_time = 0
        self.last_call_time = 0

    def __call__(self, *args, **kwargs):
        self.total_calls += 1
        try:
            start = time.perf_counter()
            result = self.func(*args, **kwargs)
            self.successful_calls += 1
            return result
        except Exception:
            self.failed_calls += 1
            raise
        finally:
            self.last_call_time = (time.perf_counter()-start)
            self.general_time += self.last_call_time

def test_counts_successful_and_failed_calls():
    @CallStatistics
    def divide(a, b):
        return a / b
    divide(10, 2)
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
    assert divide.total_calls == 2
    assert divide.successful_calls == 1
    assert divide.failed_calls == 1

def test_accumulates_call_duration():
    @CallStatistics
    def check():
        return "check"
    check()
    first_time = check.last_call_time
    check()
    second_time = check.last_call_time
    assert check.general_time == first_time + second_time

def test_keeps_statistics_independent():
    @CallStatistics
    def check():
        return "check"
    @CallStatistics
    def hello():
        return "hello"
    check()
    assert check.total_calls == 1
    assert hello.total_calls == 0