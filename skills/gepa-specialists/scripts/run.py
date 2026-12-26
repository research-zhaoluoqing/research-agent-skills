"""Offline JSON filter, no persistence."""
import json
import sys
import math


def need(ok):
    if not ok:
        raise ValueError("invalid input")


def unique(pairs):
    result = dict(pairs)
    need(len(result) == len(pairs))
    return result


def label(v):
    return type(v) == str and bool(v) and v == v.strip()


def number(v):
    return type(v) in (int, float) and math.isfinite(v)


def run(x):
    need(type(x) == dict)
    need(type(x)==dict and x)
    n=len(next(iter(x.values())))
    for k,r in x.items():
        need(label(k) and type(r)==list and n and len(r)==n and all(number(v) for v in r))
    best=list(map(max,zip(*x.values())))
    wins={k:sum(v==b for v,b in zip(r,best)) for k,r in x.items()}
    pool=[k for k in x if wins[k]]
    dominated=[k for k in pool if any(x[j]!=x[k] and all(a>=b for a,b in zip(x[j],x[k])) for j in pool)]
    for k in dominated:
        wins[k]=0
    total=sum(wins.values())
    return dict(wins=wins,dominated=dominated,probability={k:v/total for k,v in wins.items()})


def test():
    sample = '{"A":[1,1,0],"B":[0,0,1],"C":[1,0,0]}'
    x = json.loads(sample)
    y = run(x)
    need(y['probability']==dict(A=2/3,B=1/3,C=0) and y['dominated']==['C'])
    x={'a':[1],'b':[1]}
    y = run(x)
    need(y['probability']==dict(a=.5,b=.5))
    x = json.loads(sample)
    x['B'].pop()
    try:
        run(x)
    except ValueError:
        return {"passed": 3}
    raise AssertionError("invalid input accepted")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        print(json.dumps(test()))
    else:
        try:
            need(len(sys.argv) == 1)
            data = json.load(sys.stdin, object_pairs_hook=unique)
            print(json.dumps(run(data), allow_nan=False))
        except (ValueError, TypeError, ArithmeticError, IndexError, KeyError, RecursionError, StopIteration):
            print('{"status":"UNKNOWN"}')
            sys.exit(2)
