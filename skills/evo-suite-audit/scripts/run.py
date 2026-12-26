"""Offline JSON filter, no persistence."""
import json
import sys
import statistics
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


def unit(v):
    return number(v) and 0 <= v <= 1


def run(x):
    need(type(x) == list)
    a,b,rows=x
    need(isinstance(a,list) and isinstance(b,list) and a and b)
    ids=a+b
    need(all(map(label,ids)) and len(set(ids))==len(ids))
    need(type(rows)==dict and len(rows)>=3)
    for k,r in rows.items():
        need(label(k) and type(r)==list and len(r)==len(ids) and all(unit(v) for v in r))
    def corr(u,v):
        if min(u)==max(u) or min(v)==max(v):
            return None
        return round(statistics.correlation(u,v),12)
    def means(indices):
        return [statistics.mean(r[i] for i in indices) for r in rows.values()]
    result={}
    for i,key in enumerate(ids):
        col=means([i])
        rest=means([j for j in range(len(ids)) if i!=j])
        result[key]=dict(sensitivity=corr(col,rest),difficulty=1-statistics.mean(col))
    return dict(tasks=result,alignment=corr(means(range(len(a))),means(range(len(a),len(ids)))))


def test():
    sample = '[["a"],["b"],{"u":[0,1],"v":[0.5,0.5],"w":[1,0]}]'
    x = json.loads(sample)
    y = run(x)
    need(y['alignment']==-1 and y['tasks']['a']==dict(sensitivity=-1,difficulty=.5))
    x[2]['u'][0]=x[2]['w'][0]=.5
    y = run(x)
    need(y['alignment'] is None and y['tasks']['b']['sensitivity'] is None)
    x = json.loads(sample)
    x[1]=x[0]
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
