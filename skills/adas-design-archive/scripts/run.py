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
    seen=set()
    for i,(k,ops,score) in enumerate(x):
        need(strings(k) and k not in seen and type(ops)==list and ops and strings(*ops))
        need(score is None or (i<len(x)-1 and num(score)))
        seen.add(k)
    dup=[j for j,o,v in x[:-1] if o==ops]
    return dict(status='DUPLICATE' if dup else 'REVIEW',matches=dup)


def test():
    sample = '[["old",["draft","vote"],0.6],["new",["draft","check","vote"],null]]'
    x = json.loads(sample)
    o = run(x)
    need(o==dict(status='REVIEW',matches=[]))
    x[-1][1]=x[0][1]; expected=lambda y:y==dict(status='DUPLICATE',matches=['old'])
    need(expected(run(x)))
    x = json.loads(sample)
    x[-1][2]=.99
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
