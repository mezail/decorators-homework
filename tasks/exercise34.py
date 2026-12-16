import asyncio
import time

import pytest


def retry(attempts, exceptions, delay):
    def decorator(func):
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                print('number of try: ', i)
                try:
                    return await func(*args, **kwargs)
                except exceptions:
                    if i == attempts - 1:
                        raise
                    await asyncio.sleep(delay)
                    continue
        return wrapper
    return decorator

def async_measure_time(func):
    async def wrapper(*args, **kwargs):
        try:
            start = time.perf_counter()
            result = await func(*args, **kwargs)
        finally:
            print(time.perf_counter() - start)
        return result
    return wrapper

@retry(attempts=3, exceptions=ConnectionError,delay=0.5)
@async_measure_time
async def fetch_data():
    await asyncio.sleep(0.1)
    return {"status": "ok"}

def test_async_returns_result_and_prints_duration(capsys):
    assert asyncio.run(fetch_data()) == {"status": "ok"}
    text = capsys.readouterr().out
    items = []
    for line in text.splitlines():
        if not line.startswith("number of try:"):
            items.append(line)
    assert float(items[0]) > 0

def test_async_prints_duration_on_exception(capsys):
    @retry(attempts=3, exceptions=ConnectionError, delay=0.5)
    @async_measure_time
    async def error():
        await asyncio.sleep(0.1)
        raise ConnectionError
    with pytest.raises(ConnectionError):
        asyncio.run(error())
    text = capsys.readouterr().out
    items = []
    for line in text.splitlines():
        if not line.startswith("number of try:"):
            items.append(line)
    assert len(items) == 3
    assert float(items[0]) > 0

def test_async_retries_after_connection_error():
    @retry(attempts=3, exceptions=ConnectionError, delay=0.5)
    @async_measure_time
    async def error():
        await asyncio.sleep(0.1)
        error.counter += 1
        if error.counter < 2:
            raise ConnectionError
        return True
    error.counter = 0
    assert asyncio.run(error()) == True
    assert error.counter == 2

