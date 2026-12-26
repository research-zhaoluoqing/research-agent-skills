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
    old,new=x
    need(type(old)==list and type(new)==list and (old or new))
    seen={}
    entries={}
    for event in old+new:
        need(type(event)==list and len(event)==4 and all(map(label,event)))
        eid,op,key,value=event
        if eid in seen:
            need(seen[eid]==event)
            continue
        seen[eid]=event
        if op=='add':
            need(key not in entries and all(e['text']!=value for e in entries.values()))
            entries[key]=dict(text=value,help=0,harm=0)
        else:
            need(key in entries and op in ('help','harm'))
            entries[key][op]+=1
    return dict(entries=entries,history=list(seen.values()))


def test():
    sample = '[[["e1","add","a","check units"],["e2","add","b","verify date"]],[["e3","help","b","case1"],["e3","help","b","case1"]]]'
    x = json.loads(sample)
    y = run(x)
    need(y['entries']['a']==dict(text='check units',help=0,harm=0) and y['entries']['b']['help']==1)
    x=[run(x)['history'],x[1]+[['e4','harm','b','case2']]]
    y = run(x)
    need(y['entries']['b']==dict(text='verify date',help=1,harm=1) and len(y['history'])==4)
    x = json.loads(sample)
    x[1][1][1]='harm'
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
