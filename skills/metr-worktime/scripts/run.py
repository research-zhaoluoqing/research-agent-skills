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
    arms=[[],[]]
    for _,arm,*parts in x:
        flags(arm)
        nums(*parts)
        need(min(parts)>=0)
        arms[arm].append(sum(parts))
    need(all(arms) and mean(arms[0])>0)
    a,b=map(mean,arms)
    return dict(baseline=a,assisted=b,change_percent=100*(b-a)/a)


def test():
    sample = json.loads('[["a",false,10,0,0],["b",true,6,4,2]]')
    need(run(sample) == json.loads('{"baseline":10,"assisted":12,"change_percent":20}'))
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
