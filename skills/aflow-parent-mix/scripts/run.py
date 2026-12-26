"""Offline JSON filter. No file access or model calls."""
import json
import math
import sys


def need(ok):
    if not ok:
        raise ValueError("invalid or incomparable input")


def strings(*xs):
    return all(isinstance(x, str) and x and x == x.strip() for x in xs)


def num(x):
    return type(x) in (int, float) and math.isfinite(x)


def run(x):
    need(type(x) is list and x)
    need(all(type(row) is list for row in x[-1]))
    start,k,l,a,rows=x
    need(type(k)==int and 1<=k<=len(rows) and num(l) and 0<=l<=1 and num(a) and a>=0)
    scores={}
    for key,v in rows:
        need(strings(key) and key not in scores and num(v))
        scores[key]=v
    need(start in scores)
    pool=sorted(scores,key=lambda j:(-scores[j],j))[:k]
    if start not in pool: pool.append(start)
    w={j:math.exp(a*(scores[j]-scores[pool[0]])) for j in pool}
    return {j:l/len(w)+(1-l)*v/sum(w.values()) for j,v in w.items()}


def test():
    sample = '["a",1,0.2,0.4,[["a",0],["b",5],["c",3]]]'
    x = json.loads(sample)
    o = run(x)
    need(set(o)=={'a','b'} and abs(o['b']-.80463766)<1e-7 and abs(sum(o.values())-1)<1e-12)
    x[2]=1; expected=lambda y:y=={'a':.5,'b':.5}
    need(expected(run(x)))
    x = json.loads(sample)
    x[2]=1.1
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
            print(json.dumps(run(json.load(sys.stdin)), allow_nan=False))
        except (TypeError, ValueError, IndexError, OverflowError, RecursionError):
            print('{"status":"UNKNOWN"}')
            sys.exit(2)
