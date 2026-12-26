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
    ok,rows=x
    need(ok is False and type(rows)==list and rows and all(type(r)==list for r in rows))
    hits=[]
    unknown=[]
    for step,(i,role,v) in enumerate(rows,1):
        need(type(i)==int and i==step and label(role) and (v is None or type(v)==bool))
        if v is True:
            hits.append([i,role])
        if v is None:
            unknown.append(i)
    first=hits[0] if hits and (not unknown or hits[0][0]<unknown[0]) else None
    return dict(decisive=hits,unknown=unknown,earliest=first,
                status='FOUND' if first else 'UNKNOWN' if unknown else 'NONE')


def test():
    sample = '[false,[[1,"planner",false],[2,"worker",true],[3,"judge",true]]]'
    x = json.loads(sample)
    y = run(x)
    need(y['earliest']==[2,'worker'] and len(y['decisive'])==2)
    x[1][0][2]=None
    y = run(x)
    need(y['earliest'] is None and y['status']=='UNKNOWN')
    x = json.loads(sample)
    x[0]=True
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
