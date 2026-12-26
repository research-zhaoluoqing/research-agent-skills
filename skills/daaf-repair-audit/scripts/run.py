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
    rows(x,4)
    for _,a,b,c in x:
        flags(a,b,c)
    failed=[r for r in x if not r[1]]
    clean=[r for r in x if r[1]]
    return dict(recovery=mean(r[3] for r in failed) if failed else None,
                rerun=mean(r[2] for r in failed) if failed else None,
                regression=mean(not r[3] for r in clean) if clean else None)


def test():
    sample = json.loads('[["a",false,false,true],["b",true,true,true]]')
    need(run(sample) == json.loads('{"recovery":1,"rerun":0,"regression":0}'))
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
