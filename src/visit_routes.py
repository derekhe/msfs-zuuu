"""Short, reproducible connectivity preview from MSFS airport source data. No ATC or running sim required."""
from collections import defaultdict
from math import dist
from itertools import pairwise
import networkx as nx

def taxi_preview(layout):
    points=layout['points']
    xy=[q['xy'] for q in points]
    runway=defaultdict(set)
    stop={i for i,p in enumerate(points) if p['type']=='HOLD_SHORT'}
    for e in layout['edges']:
        if e['type']=='RUNWAY':
            runway[e['name']].update([e['start'],e['end']])
    on_run=set.union(*runway.values())
    g=nx.Graph()
    for e in layout['edges']:
        a,b=e['start'],e['end']
        if a in on_run or b in on_run:continue
        if e['type'] not in ('TAXI','PATH','PARKING'):continue
        g.add_edge(a,b,w=dist(xy[a],xy[b]),label=e.get('name','') if e['type']=='TAXI' else '')
    result={}
    for pair,nodes in sorted(runway.items()):
        profile=sorted(nodes,key=lambda n:xy[n][1])
        for end,threshold in zip(pair.split('/'),(profile[0],profile[-1])):
            dest=min(stop,key=lambda n:dist(xy[n],xy[threshold]))
            assert dist(xy[dest],xy[threshold])<250
            gp=g.copy()
            gp.remove_nodes_from(stop-{dest})
            lengths,paths=nx.single_source_dijkstra(gp,dest,weight='w')
            nodes_to_stop=[-1]*len(points)
            names={}
            stands={}
            for st in layout['stands']:
                idx=st['index']
                path=paths[idx][::-1]
                assert path[-1]==dest and not (set(path[:-1])&stop) and not(set(path)&on_run)
                turns=[]
                for a,b in pairwise(path):
                    assert nodes_to_stop[a] in (-1,b)
                    nodes_to_stop[a]=b
                    name=gp[a][b]['label']
                    if name and (not turns or turns[-1]!=name):
                        turns.append(name)
                names[st['number']]=turns
                stands[st['number']]=round(lengths[idx])
            result[end]=[dest,nodes_to_stop,stands,names]
    assert set(result)=={'02L','20R','02R','20L'} and len(layout['stands'])==185
    return result

if __name__=='__main__':
    from pathlib import Path
    import json
    test=taxi_preview(json.loads(Path('data/airfield.json').read_bytes()))
    print({k:(v[0],v[2][109],v[3][109]) for k,v in test.items()})
