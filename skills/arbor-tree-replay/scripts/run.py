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
    ev, todo, repair, parents = {}, [], [], {}
    for i,(key,parent,version,state,note) in enumerate(x):
        need(strings(key,version,note) and key not in parents)
        if i==0:
            need(parent is None and state=='root')
        else:
            need(parent in parents and parent not in todo)
            need(state in ['pending','error','support','refute'])
        parents[key]=parent
        ev[key]=[]
        if state=='pending': todo.append(key)
        if state=='error': repair.append(key)
        if state in ['support','refute']:
            a=key
            while a is not None:
                ev[a].append([key,state])
                a=parents[a]
    return dict(evidence=ev,pending=todo,repair=repair)


def test():
    sample = '[["r",null,"v0","root","goal"],["h","r","v1","support","observed"],["j","h","v1","pending","check"],["e","r","v0","error","timeout"]]'
    x = json.loads(sample)
    o = run(x)
    need(o['evidence']['r']==[['h','support']] and o['repair']==['e'] and o['pending']==['j'])
    x[1][3]='refute'; expected=lambda y:y['evidence']['r']==[['h','refute']]
    need(expected(run(x)))
    x = json.loads(sample)
    x[1][1]='missing'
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
