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


def run(x):
    need(type(x) is list and x)
    rows(x,3)
    graph={}
    for k,action,deps in x:
        need(label(action) and type(deps)==list and all(j in graph for j in deps))
        graph[k]=deps
    pending=[x[-1][0]]
    seen=set()
    while pending:
        k=pending.pop()
        if k not in seen:
            seen.add(k)
            pending.extend(graph[k])
    actions=[a for k,a,_ in x if k in seen]
    return dict(roots=[k for k in graph if k in seen and not graph[k]],
                repeated=sorted({a for a in actions if actions.count(a)>1}))


def test():
    sample = json.loads('[["s1","read",[]],["s2","lookup",["s1"]],["s3","lookup",["s2"]]]')
    need(run(sample) == json.loads('{"roots":["s1"],"repeated":["lookup"]}'))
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
