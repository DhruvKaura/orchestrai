import time


def retry(func, retries=3, delay=2):
    last_exception = None

    for attempt in range(retries):
        try:
            return func()
        except Exception as e:
            print(f"Retry {attempt + 1} failed: {e}")
            last_exception = e
            time.sleep(delay)

    raise last_exception