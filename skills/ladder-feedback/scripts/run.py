"""Offline JSON filter, no persistence."""
import json
import sys
from fractions import Fraction
import math


def need(ok):
    if not ok:
        raise ValueError("invalid input")


def unique(pairs):
    result = dict(pairs)
    need(len(result) == len(pairs))
    return result


def number(v):
    return type(v) in (int, float, Fraction) and math.isfinite(v)


def unit(v):
    return number(v) and 0 <= v <= 1


def run(x):
    need(type(x) == list)
    step,losses=x
    need(unit(step) and step>0 and type(losses)==list and losses and all(unit(v) for v in losses))
    eta=Fraction(str(step))
    last=None
    out=[]
    for v in losses:
        loss=Fraction(str(v))
        if last is None or loss<last-eta:
            last=eta*math.floor(loss/eta+Fraction(1,2))
        out.append(float(last))
    return dict(released=out)


def test():
    sample = '[0.05,[0.5,0.49,0.39]]'
    x = json.loads(sample)
    y = run(x)
    need(y['released']==[.5,.5,.4])
    x=[.1,[.55,.5,.49]]
    y = run(x)
    need(y['released']==[.6,.6,.5])
    x = json.loads(sample)
    x[0]=0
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
            data = json.load(sys.stdin, object_pairs_hook=unique, parse_float=Fraction)
            print(json.dumps(run(data), allow_nan=False))
        except (ValueError, TypeError, ArithmeticError, IndexError, KeyError, RecursionError, StopIteration):
            print('{"status":"UNKNOWN"}')
            sys.exit(2)
