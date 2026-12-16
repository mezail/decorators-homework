import pytest


def register(func_name):
    def decorator(func):
        if func_name not in registry:
            registry[func_name] = func
        else:
            raise ValueError
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return decorator

registry = {}

@register("create_user")
def create_user():
    return "Created"

@register("delete_user")
def delete_user():
    return "Deleted"

def test_registers_function_at_definition():
    key = "check_function"
    @register(key)
    def check_user():
        return "Checked"
    assert registry[key].__name__ == 'check_user'
    assert registry[key]() == "Checked"

def test_rejects_duplicate_name():
    @register("update_user")
    def update_user():
        pass
    with pytest.raises(ValueError):
        @register("update_user")
        def update_user():
            pass