"""Small, offline, standard-library research diagnostic."""
import json
import math
from statistics import mean
import sys


def need(condition):
    if not condition:
        raise ValueError("invalid input")


def label(value):
    return type(value) is str and value and value.strip() == value


def rows(data, width):
    need(type(data) is list and data)
    seen = set()
    for row in data:
        need(type(row) is list and len(row) == width)
        need(label(row[0]) and row[0] not in seen)
        seen.add(row[0])


def nums(*values):
    need(all(type(v) in (int, float) and math.isfinite(v) for v in values))


def run(x):
    need(type(x) is list and x)
    rows(x,2)
    bars={}
    for k,v in x:
        nums(v)
        need(0<=v<=1)
        bars[k]=('#'*round(10*v)).ljust(10,'.')
    return bars


def test():
    sample = json.loads('[["A",0.5],["B",0.5]]')
    need(run(sample) == json.loads('{"A":"#####.....","B":"#####....."}'))
    for bad in [[], [None]]:
        try:
            run(bad)
        except (ValueError, TypeError):
            continue
        raise AssertionError("bad input accepted")
    return {"passed": 3}


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        print(json.dumps(test()))
    else:
        try:
            need(len(sys.argv) == 1)
            print(json.dumps(run(json.load(sys.stdin)), allow_nan=False))
        except (TypeError, ValueError, ArithmeticError, RecursionError):
            print('{"status":"UNKNOWN"}')
            sys.exit(2)
