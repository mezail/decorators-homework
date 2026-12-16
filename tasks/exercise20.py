import pytest

def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


@count_calls
def hello():
    return "Hello"

hello()
hello()
hello()
print(hello.call_count)

def test_count_value():
    assert hello.call_count == 3

def test_function_independence():
    @count_calls
    def new():
        return "new"

    @count_calls
    def wow():
        return "wow"
    new()
    wow()
    wow()
    assert new.call_count == 1
    assert wow.call_count == 2

def test_return_value():
    @count_calls
    def bye():
        return "bye"
    assert bye() == "bye"

def test_negative():
    @count_calls
    def amazing():
        return "amazing"
    with pytest.raises(TypeError):
        amazing(2,4,5)
    assert amazing.call_count == 1
