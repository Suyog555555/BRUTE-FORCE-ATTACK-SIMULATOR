import time

def measure_time(func, *args, **kwargs):
    """Measure execution time of a function."""
    start = time.time()
    result = func(*args, **kwargs)
    end = time.time()
    print(f"[INFO] Execution time: {end - start:.4f} seconds")
    return result
