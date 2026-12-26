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
    need(all(type(row) is list for row in x))
    valid,rejected,seen={},[],set()
    for k,p,ok,q,c in x:
        need(strings(k,p) and k not in seen and p==x[0][1] and type(ok)==bool)
        seen.add(k)
        if not ok: rejected.append(k); continue
        need(num(q) and num(c) and c>=0)
        valid[k]=(q,c)
    need(valid)
    dom={k:[j for j,(a,b) in valid.items() if a>=q and b<=c and (a>q or b<c)] for k,(q,c) in valid.items()}
    return dict(frontier=[k for k in dom if not dom[k]],witnesses={k:v for k,v in dom.items() if v},rejected=rejected)


def test():
    sample = '[["a","p",true,5,1],["b","p",true,7,3],["c","p",true,4,1],["d","p",false,null,null]]'
    x = json.loads(sample)
    o = run(x)
    need(o==dict(frontier=['a','b'],witnesses={'c':['a']},rejected=['d']))
    x[2][3]=5; expected=lambda y:y['frontier']==['a','b','c']
    need(expected(run(x)))
    x = json.loads(sample)
    x[1][1]='other'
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
