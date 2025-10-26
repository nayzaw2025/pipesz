# Pipesz

A simple Python package for piping data through functions.

## Install
pip install git+https://github.com/nayzaw2025/pipesz.git

## Usage
from pipesz import pipe
result = pipe([1,2,3], lambda x: sum(x))
print(result)  # 6
