import sys
import time
from functools import wraps
import resource
from typing import Callable, Any

show_benchmarks: bool = False


def benchmark_time(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Decorator to measure the wall-clock execution time of a function.
    """
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        if show_benchmarks:
            print(f"[Benchmark] '{func.__name__}' execution time: {execution_time:.6f} seconds", file=sys.stderr)
        return result
    return wrapper


def benchmark_resources(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Decorator to measure peak RAM and CPU time used by a function.
    Works natively on Unix/Linux systems (inside Docker).
    """
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_usage = resource.getrusage(resource.RUSAGE_SELF)
        start_user_cpu = start_usage.ru_utime
        start_system_cpu = start_usage.ru_stime

        result = func(*args, **kwargs)

        end_usage = resource.getrusage(resource.RUSAGE_SELF)
        end_user_cpu = end_usage.ru_utime
        end_system_cpu = end_usage.ru_stime

        # On Linux, ru_maxrss is reported in kilobytes, so convert to Megabytes
        peak_memory_mb = end_usage.ru_maxrss / 1024.0
        
        user_cpu_used = end_user_cpu - start_user_cpu
        system_cpu_used = end_system_cpu - start_system_cpu

        if show_benchmarks:
            print(
                f"[Benchmark] '{func.__name__}' resource usage:\n"
                f"Peak Memory: {peak_memory_mb:.2f} MB\n"
                f"User CPU Time: {user_cpu_used:.6f}s\n"
                f"System CPU Time: {system_cpu_used:.6f}s",
                file=sys.stderr
            )
        return result
    return wrapper