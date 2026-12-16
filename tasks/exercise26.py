import time

import pytest


def retry(attempts, exceptions, delay):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for i in range(attempts):
                print(i)
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if i == attempts - 1:
                        raise
                    time.sleep(delay)
                    continue
        return wrapper
    return decorator

def test_returns_on_first_success():
    @retry(attempts=3, exceptions=(ConnectionError,), delay=2)
    def get_data():
        get_data.counter += 1
        return "data"
    get_data.counter = 0
    assert get_data() == "data"
    assert get_data.counter == 1

def test_retries_after_connection_error():
    @retry(attempts=3, exceptions=(ConnectionError,), delay=0)
    def get_data_with_exception():
        get_data_with_exception.counter += 1
        if get_data_with_exception.counter < 2:
            raise ConnectionError
        return "data"
    get_data_with_exception.counter = 0
    assert get_data_with_exception() == "data"
    assert get_data_with_exception.counter == 2

def test_raises_after_attempts_are_exhausted():
    @retry(attempts=3, exceptions=(ConnectionError,), delay=0)
    def get_error():
        get_error.counter += 1
        raise ConnectionError
    get_error.counter = 0
    with pytest.raises(ConnectionError):
        get_error()
    assert get_error.counter == 3

def test_does_not_retry_other_exceptions():
    @retry(attempts=3, exceptions=(ConnectionError,), delay=0)
    def get_error():
        get_error.counter += 1
        raise ValueError
    get_error.counter = 0
    with pytest.raises(ValueError):
        get_error()
    assert get_error.counter == 1


