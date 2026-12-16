import pytest


def cache_result(func):
    cache = {}
    def wrapper(*args, **kwargs):
        if args not in cache:
            cache[args] = func(*args, **kwargs)
        return cache[args]
    def cache_clear():
        cache.clear()
    wrapper.cache_clear = cache_clear
    return wrapper

@cache_result
def square(x):
    print("Calculating")
    return x * x

def test_reuses_cached_result(capsys):
    square.cache_clear()
    square(2)
    assert square(2) == 4
    assert capsys.readouterr().out == "Calculating\n"

def test_caches_different_arguments_separately():
    square.cache_clear()
    assert square(3) == 9
    assert square(4) == 16

def test_cache_clear_forces_recalculation(capsys):
    square.cache_clear()
    square(5)
    square.cache_clear()
    square(5)
    assert capsys.readouterr().out == "Calculating\nCalculating\n"

def test_does_not_cache_exceptions(capsys):
    @cache_result
    def check():
        print("hello")
        raise ValueError
    with pytest.raises(ValueError):
        check()
    with pytest.raises(ValueError):
        check()
    assert capsys.readouterr().out == "hello\nhello\n"
