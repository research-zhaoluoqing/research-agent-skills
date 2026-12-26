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
    groups={}; seen=set()
    for g,q,*v in x:
        need(strings(g,q) and (g,q) not in seen and len(v)==7 and all(type(t)==int and t in (0,1) for t in v))
        seen.add((g,q))
        groups.setdefault(g,[]).append(v)
    A,B,C,D,T,P,Z=[100*sum(sum(r[i] for r in rows)/len(rows) for rows in groups.values())/len(groups) for i in range(7)]
    return dict(groups=len(groups),sampling=((A-C)+(B-D))/2,compute=((A-B)+(C-D))/2,transfer=D-T,organization=Z-T,misroute=P-T,interaction=A-C-B+D,total=A-T)


def test():
    sample = '[["g","q",1,1,1,1,0,1,0]]'
    x = json.loads(sample)
    o = run(x)
    need(o['transfer']==o['misroute']==o['total']==100 and o['organization']==0)
    x.extend([['h',str(i),1,0,1,0,0,0,0] for i in range(2)]); expected=lambda y:y['transfer']==y['compute']==50 and y['sampling']==0
    need(expected(run(x)))
    x = json.loads(sample)
    x[0].pop()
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
