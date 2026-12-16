import pytest


def validate_result(func1):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            if func1(result):
                return result
            raise ValueError

        return wrapper
    return decorator

@validate_result(lambda x: x > 0)
def calculate():
    return 10

def test_returns_valid_result_unchanged():
    @validate_result(lambda x: x > 0)
    def add(a,b):
        return a+b
    assert add(1, b=2) == 3

def test_rejects_invalid_result():
    @validate_result(lambda x: x > 0)
    def add(a,b):
        return a+b
    with pytest.raises(ValueError):
        add(1, -2)
