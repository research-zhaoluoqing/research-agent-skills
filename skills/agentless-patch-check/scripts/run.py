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


def flags(*values):
    need(all(type(v) is bool for v in values))


def run(x):
    need(type(x) is list and x)
    rows(x,5)
    for _,*checks in x:
        flags(*checks)
    return dict(review=[key for key,*checks in x if all(checks)])


def test():
    sample = json.loads('[["p1",true,true,false,true],["p2",true,true,true,true]]')
    need(run(sample) == json.loads('{"review":["p2"]}'))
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
