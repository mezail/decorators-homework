import pytest

def validate_types(type1, type2):
    def decorator(func):
        def wrapper(*args, **kwargs):
            if len(args) != 2:
                raise TypeError("You must provide two arguments")
            if type(args[0]) != type1:
                raise TypeError("first argument is not valid type")
            if type(args[1]) != type2:
                raise TypeError("second argument is not valid type")
            return func(*args, **kwargs)
        return wrapper
    return decorator


@validate_types(int, int)
def add(a, b):
    return a + b

print(add(2, 3))

def test_return_value():
    assert add(2, 3) == 5

def test_negative_first_arg():
    with pytest.raises(TypeError):
        add("2",3)

def test_negative_second_arg():
    with pytest.raises(TypeError):
        add(2,"3")

def test_negative_bool_type():
    with pytest.raises(TypeError):
        add(2,False)

def test_rejects_too_few_arguments():
    with pytest.raises(TypeError):
        add(2)

def test_rejects_too_many_arguments():
    with pytest.raises(TypeError):
        add(2,3, 5)