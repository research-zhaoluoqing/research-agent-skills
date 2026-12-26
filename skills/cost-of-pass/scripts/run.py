"""Small, offline, standard-library research diagnostic."""
import json
import math
from statistics import mean
import sys


def need(condition):
    if not condition:
        raise ValueError("invalid input")


def nums(*values):
    need(all(type(v) in (int, float) and math.isfinite(v) for v in values))


def run(x):
    need(type(x) is list and x)
    c,p,a,b,u,v,w=x
    need(type(a)==type(b)==list and len(a)==len(b)==6)
    nums(c,p,w,*a,*b)
    need(min(c,p,w,*a,*b)>=0 and p<=1 and type(u)==type(v)==int and min(u,v)>=0)
    delta=sum(b)-sum(a)
    return dict(expected=c/p if p else None,extra_cost=delta,net=(v-u)*w-delta)


def test():
    sample = json.loads('[2,0.5,[0,2,0,0,1,0],[1,2,0,0,2,0],1,2,5]')
    need(run(sample) == json.loads('{"expected":4,"extra_cost":2,"net":3}'))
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
