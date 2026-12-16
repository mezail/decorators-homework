from functools import wraps
import pytest

def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print("Calling", func.__name__)
        print("Args: ", args)
        print("Kwargs: ", kwargs)
        print("Result: ", result)
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

add(2, 3)

def test_return_value():
    result = add(2, 3)
    assert result == 5

def test_metadata():
    assert add.__name__ == "add"

def test_negative():
    with pytest.raises(TypeError):
        add(2,4,5)

def test_args(capsys):
    add(2, 3)
    captured = capsys.readouterr()
    assert captured.out == "Calling add\nArgs:  (2, 3)\nKwargs:  {}\nResult:  5\n"