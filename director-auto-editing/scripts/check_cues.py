"""Validate a timed emphasis-event plan before rendering."""
import json, math, sys
from pathlib import Path

def check(doc):
    def require(test, msg):
        if not test:
            raise ValueError(msg)
    def number(x):
        return type(x) in (float,int) and math.isfinite(x)
    fps, duration = doc['fps'], doc['duration']
    require(number(fps) and fps > 0 and number(duration) and duration > 0, 'invalid fps/duration')
    groups, cues = doc['groups'], doc['cues']
    require(type(groups) is list and type(cues) is list, 'groups/cues must be lists')
    require(all(type(group) is list and group for group in groups),'empty group')
    ids = [i for g in groups for i in g]
    require(all(type(i) is str and i.strip() for i in ids) and len(ids)==len(set(ids)), 'invalid or repeated semantic id')
    by_id = {}
    for c in cues:
        k=c['id']
        require(k in ids and k not in by_id, f'{k}: unplanned or duplicate')
        for key in ('text','motion_in','motion_out','sound_in','sound_out'):
            require(type(c[key]) is str and c[key].strip() and c[key].lower().strip() not in ('none','null','silent','无','静音'), f'{k}: missing {key}')
        a,b,d,e,i,o = (c[key] for key in ('start','settle','leave','end','in_at','out_at'))
        require(all(map(number,(a,b,d,e,i,o))), f'{k}: invalid times')
        require(0<=a<b<d<e<=duration and min(b-a,d-b,e-d)*fps>=.999, f'{k}: keyframe order or duration')
        require(0<=i<o<duration and max(abs(a-i),abs(d-o))*fps<=1.001, f'{k}: sound sync')
        by_id[k]=c
    require(set(by_id)==set(ids), f'missing cues {set(ids)-set(by_id)}')
    for group in groups:
        for field in ('in_at','leave','out_at'):
            marks=sorted(by_id[k][field] for k in group)
            require(all((v-u)*fps>=.999 for u,v in zip(marks,marks[1:])),f'{group}: separate {field} by at least one frame')
        for first,second in zip(group,group[1:]):
            require((by_id[second]['start']-by_id[first]['start'])*fps>=.999, f'{first}/{second}: separate the spoken beats')
    return len(ids)

if __name__=='__main__':
    try:
        count=check(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig')))
        print(f'OK: {count} emphasis cues, {count*2} sound onsets')
    except (ValueError,KeyError,TypeError,IndexError,AttributeError,OSError) as err:
        sys.exit(f'Check failed: {err}')
