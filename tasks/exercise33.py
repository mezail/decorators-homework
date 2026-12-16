from functools import wraps
import time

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

def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            start = time.perf_counter()
            result = func(*args, **kwargs)
        finally:
            print(time.perf_counter() - start)
        return result
    return wrapper

def retry(attempts, exceptions, delay):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(attempts):
                print("number of try:", i)
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if i == attempts - 1:
                        raise
                    time.sleep(delay)
                    continue
        return wrapper
    return decorator

def validate_result(predict):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            if result.find(predict) != -1:
                return result
            raise ValueError

        return wrapper
    return decorator

@retry(attempts=3, exceptions=ConnectionError,delay=0.5)
@measure_time
@log_calls
@validate_result('Deleted user')
def get_user(user_id):
    return f"Deleted user {user_id}"

def test_successful_call_returns_result_and_logs(capsys):
    assert get_user(1) == "Deleted user 1"
    text = capsys.readouterr().out
    result = text.split("Result:  Deleted user 1")
    assert float(result[1]) > 0
    assert "number of try: 0\nCalling get_user\nArgs:  (1,)\nKwargs:  {}\nResult:  Deleted user 1\n" in text

def test_measures_each_retry_attempt(capsys):
    @retry(attempts=3, exceptions=ConnectionError, delay=0.5)
    @measure_time
    @log_calls
    @validate_result('Deleted user')
    def check():
        raise ConnectionError
    with pytest.raises(ConnectionError):
        check()
    text = capsys.readouterr().out
    items = []
    for line in text.splitlines():
        if not line.startswith("number of try:"):
            items.append(line)
    assert len(items) == 3

def test_measures_all_retry_attempts_together(capsys):
    @measure_time
    @retry(attempts=3, exceptions=ConnectionError, delay=0.5)
    @log_calls
    @validate_result('Deleted user')
    def check():
        raise ConnectionError
    with pytest.raises(ConnectionError):
        check()
    text = capsys.readouterr().out
    items = []
    for line in text.splitlines():
        if not line.startswith("number of try:"):
            items.append(line)
    assert len(items) == 1