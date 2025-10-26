"""Pipesz: Simple functional pipe."""

__version__ = "0.1.0"

def pipe(data, *funcs):
    """Apply functions sequentially: pipe(1, inc, double)"""
    result = data
    for f in funcs:
        result = f(result)
    return result

# Example:
# from pipesz import pipe
# inc = lambda x: x + 1
# double = lambda x: x * 2
# print(pipe(5, inc, double))  # → 12
