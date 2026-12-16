def track_history(func):

    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            wrapper.history.append({'args': args, 'kwargs': kwargs, 'result': result})
            return result
        except Exception as e:
            wrapper.history.append({'args': args, 'kwargs': kwargs, 'result': type(e)})
    wrapper.history = []
    return wrapper

@track_history
def add(a, b):
    return a + b

def test_records_calls_in_order():
    add(1, 2)
    add(3, 4)
    assert add.history == [{'args': (1, 2), 'kwargs': {}, 'result': 3}, {'args': (3, 4), 'kwargs': {}, 'result': 7}]

def test_keeps_histories_independent():
    @track_history
    def check():
        return "check"
    @track_history
    def hello():
        return "hello"
    check()
    assert check.history == [{'args': (), 'kwargs': {}, 'result': "check"}]
    assert hello.history == []

def test_records_exception_type():
    @track_history
    def error():
        raise TypeError()
    error()
    assert error.history == [{'args': (), 'kwargs': {}, 'result': TypeError}]