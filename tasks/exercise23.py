import pytest


def repeat(times):
    if times < 1:
        raise ValueError('times must be equal or more than 1')
    def decorator(func):
        def wrapper(*args, **kwargs):
            for i in range(times-1):
                func(*args, **kwargs)
            return func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(1)
def hello():
    print("Hello")

def test_repeats_requested_number_of_times():
    @repeat(2)
    def check():
        check.counter += 1
    check.counter = 0
    check()
    assert check.counter == 2

def test_runs_once():
    @repeat(1)
    def check():
        check.counter += 1
    check.counter = 0
    check()
    assert check.counter == 1

def test_returns_last_result():
    @repeat(3)
    def check():
        check.counter += 1
        return check.counter
    check.counter = 0
    assert check() == 3

def test_passes_arguments():
    @repeat(3)
    def add(a, b):
        return a+b
    assert add(1, b = 2) == 3

def test_rejects_zero_repetitions():
    with pytest.raises(ValueError):
        @repeat(0)
        def check():
            pass

def test_rejects_negative_repetitions():
    with pytest.raises(ValueError):
        @repeat(-1)
        def check():
            pass

