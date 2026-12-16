import pytest


def require_role(role):
    def decorator(func):
        def wrapper(*args, **kwargs):
            if role == args[0]['role']:
                return func(*args, **kwargs)
            raise PermissionError
        return wrapper
    return decorator

@require_role("admin")
def delete_user(user, user_id):
    return f"Deleted {user_id}"

admin = {"name": "Alex", "role": "admin"}
guest = {"name": "Bob", "role": "guest"}

def test_allows_user_with_required_role():
    assert delete_user(admin, guest) == f"Deleted {guest}"

def test_denies_user_without_required_role():
    @require_role("admin")
    def check_user(user, user_id):
        check_user.counter +=1
        return f"Checked {user_id}"
    check_user.counter =0
    with pytest.raises(PermissionError):
        check_user(guest, guest)
    assert check_user.counter ==0