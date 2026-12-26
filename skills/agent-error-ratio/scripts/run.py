"""Offline JSON filter, no persistence."""
import json
import sys


def need(ok):
    if not ok:
        raise ValueError("invalid input")


def unique(pairs):
    result = dict(pairs)
    need(len(result) == len(pairs))
    return result


def label(v):
    return type(v) == str and bool(v) and v == v.strip()


def run(x):
    need(type(x) == list)
    a,b,rows=x
    need(label(a) and a==b and type(rows)==list and rows and all(type(r)==list for r in rows))
    seen=set()
    one=team=fixed=broken=0
    for q,i,j in rows:
        need(label(q) and q not in seen and all(type(t)==int and t in (0,1) for t in (i,j)))
        seen.add(q)
        one+=i
        team+=j
        fixed+=i>j
        broken+=j>i
    n=len(rows)
    return dict(n=n,single_errors=one,team_errors=team,single=one/n,team=team/n,ratio=team/one if one else None,
                delta=(team-one)/n,fixed=fixed,broken=broken)


def test():
    sample = '["p","p",[["a",1,0],["b",0,1],["c",0,1]]]'
    x = json.loads(sample)
    y = run(x)
    need(y['ratio']==2 and y['fixed']==1 and y['broken']==2)
    x[2]=[['z',0,1]]
    y = run(x)
    need(y['ratio'] is None and y['delta']==1)
    x = json.loads(sample)
    x[1]='q'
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
