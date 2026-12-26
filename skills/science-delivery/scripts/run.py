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
    rows(x,5)
    for _,ran,ok,h,c in x:
        flags(ran,ok,h)
        nums(c)
        need(c>=0 and (ran or not ok))
    return dict(executed=mean(r[1] for r in x),correct=mean(r[2] for r in x),
                autonomous=mean(r[2] and not r[3] for r in x),cost=sum(r[4] for r in x))


def test():
    sample = json.loads('[["a",true,false,false,2],["b",true,true,true,1]]')
    need(run(sample) == json.loads('{"executed":1,"correct":0.5,"autonomous":0,"cost":3}'))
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
