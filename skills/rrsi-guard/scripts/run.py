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


def flags(*values):
    need(all(type(v) is bool for v in values))


def run(x):
    need(type(x) is list and x)
    clear,cost,cap,data=x
    flags(clear)
    nums(cost,cap)
    need(min(cost,cap)>=0)
    rows(data,3)
    losses=[]
    for key,a,b in data:
        nums(a,b)
        if b<a:
            losses.append(key)
    return dict(regressions=losses,eligible=clear and cost<=cap and not losses)


def test():
    sample = json.loads('[true,3,4,[["a",1,3],["b",2,1]]]')
    need(run(sample) == json.loads('{"regressions":["b"],"eligible":false}'))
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
