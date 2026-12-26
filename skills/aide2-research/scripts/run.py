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
    rows(x,3)
    chosen, best = [], []
    for _,i,scores in x:
        need(type(scores)==list and type(i)==int and 0<=i<len(scores))
        nums(*scores)
        chosen.append(scores[i])
        best.append(max(scores))
    return dict(submitted=mean(chosen), ceiling=mean(best))


def test():
    sample = json.loads('[["x",0,[0.5,0.9]]]')
    need(run(sample) == json.loads('{"submitted":0.5,"ceiling":0.9}'))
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
