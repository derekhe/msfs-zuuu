"""Consistency of the SDK-produced airport, jetways, pavement, passengers and vehicle network.
This test does not connect to a simulator or claim to test ATC/service dispatch.
"""
from collections import Counter,defaultdict
from configparser import ConfigParser
from pathlib import Path
import json,struct,uuid
import xml.etree.ElementTree as ET
import networkx as nx

def report(k):
 return json.loads(Path(f'data/{k}.json').read_bytes())
def airport_bgl(f,src):
 assert f.stat().st_mtime+1>=src.stat().st_mtime
 raw=f.read_bytes()
 assert struct.unpack_from('<II',raw)==(0x19920201,56)
 records={}
 for j in range(struct.unpack_from('<I',raw,20)[0]):
  kind,c,tiles,idx,n=struct.unpack_from('<5I',raw,56+20*j)
  assert n==tiles*16
  rows=list(struct.iter_unpack('<4I',raw[idx:idx+n]))
  assert all(off+size<=len(raw) and size>0 and num>0 for _,num,off,size in rows)
  records[kind]=sum(r[1] for r in rows)
 assert records.get(3)==1
 return raw
def animation(out,raw,jets):
 expected=report('jetway');title=expected['title']
 assert all(x.find('./SceneryObject/SimObject').get('containerTitle')==title for x in jets)
 assert raw.count(title.encode())==len(jets)
 folder=out/'SimObjects/Landmarks'/title
 sim=ConfigParser();sim.read(folder/'sim.cfg')
 assert sim['fltsim.0']['title']==title
 folder=folder/'model'
 model=ET.parse(folder/'Bridge.xml').getroot()
 ik={e.get('Name'):(e.findtext('Start'),e.findtext('End')) for e in model.findall('IKChain')}
 assert len(ik)==3 and ik=={x[0]:tuple(x[1:3]) for x in expected['chains']}
 moves={e.get('name') for e in model.findall('Animation')}
 assert len(moves)==8
 lods=model.findall('./LODS/LOD')
 assert len(lods)==len(expected['lods'])
 for item,ref in zip(lods,expected['lods']):
  assert float(item.get('MinSize'))==ref['minSize']
  g=json.loads((folder/item.get('ModelFile')).read_bytes())
  for b in g['buffers']:assert (folder/b['uri']).stat().st_size==b['byteLength']
  nodes={v['name'] for v in g['nodes']}
  assert all({a,b}<=nodes for a,b in ik.values())
  assert moves=={x['name'] for x in g['animations']}
  assert all(a['channels'] and a['samplers'] for a in g['animations'])
  # SDK batches all materials of a mesh into shared index and vertex buffers.
  triangles=0
  for m in g['meshes']:
   spans=defaultdict(list)
   for p in m['primitives']:
    sub=p['extras']['ASOBO_primitive']
    count=sub['PrimitiveCount'];offset=sub.get('StartIndex',0)
    assert sub.get('BaseVertexIndex',0)+sub['VertexCount']<=g['accessors'][p['attributes']['POSITION']]['count']
    spans[p['indices']].append((offset,offset+count*3))
    triangles+=count
   for key,pairs in spans.items():
    end=0
    for first,last in sorted(pairs):
     assert first==end and last>first
     end=last
    assert end==g['accessors'][key]['count']
  assert triangles==ref['triangles'],(triangles,ref)
 perf={}
 for t in ['0','50','100']:
  result=report('pbb-'+t)
  assert set(result)=={x.get('parkingNumber')for x in jets}
  error=max(abs(b['error_m'])for b in result.values()) if t!='50' else None
  z=max(abs(b['wheel_ground_z'])for b in result.values())
  assert (error is None or error<.002) and z<.001
  perf[t]=dict(residual_m=error,max_wheel_ground_error_m=z)
 narrow=report('pbb-class-c')
 assert all(set(sample)==set(result) for sample in narrow.values())
 dz=max(abs(t['wheel_z']) for sample in narrow.values() for t in sample.values())
 dr=max(t['error_m'] for t in narrow['100'].values())
 assert dz<.001 and dr<.002
 perf['marked_nose_wheel_class_c']=dict(stands=len(result),poses=len(narrow),residual_m=dr,max_wheel_ground_error_m=dz)
 return dict(links=len(jets),bgl_title_records=raw.count(title.encode()),lods=len(lods),ik_chains=len(ik),animations=len(moves),blender_transforms=perf)
def pavement(out,raw,a):
 folder=out/'MaterialLibs/ctu-zuuu-pavement'
 m=ET.parse(folder/'Library.xml').getroot()
 keys={i.get('Guid') for i in m.findall('Material')}
 assert len(keys)>=4 and all(uuid.UUID(k).bytes_le in raw for k in keys)
 assert {t.get('surface') for t in a.iter() if t.get('surface','').startswith('{')}<=keys
 images=list(folder.glob('*.ktx2'))
 assert len(images)==len(keys)
 for im in images:
  with im.open('rb') as f:assert f.read(12)==b'\xabKTX 20\xbb\r\n\x1a\n'
 return dict(library=len(keys),aprons=len(a.find('Aprons')),paint=Counter(q.tag for q in a.find('PaintedElements')),taxi_signs=len(a.findall('TaxiwaySign')))
def passenger_graphs(src,dest,stands):
 files={f.name for f in dest.glob('*.cfg')}
 recs={'navigation_graph_ZUUU_'+x['graph']+'.cfg':x for x in report('passengers')}
 assert files==set(recs)=={f.name for f in src.glob('*.cfg')}
 paths={'GATE_TO_STAND_'+x.get('name')+'_'+x.get('number')+'_'+x.get('suffix'):x.get('passengerAccessType')+'_WAITING_SPOT'
       for x in stands if x.get('passengerAccessType')}
 joins={};arrivals={};nodes=edges=0;tags=Counter()
 for name,reporting in recs.items():
  q=dest/name
  assert q.read_bytes()==(src/name).read_bytes()
  g=ConfigParser(interpolation=None);g.read(q)
  ids={n['name']:n for s,n in g.items() if s.startswith('Node.')}
  lines={e['name']:e for s,e in g.items() if s.startswith('Edge.')}
  for k,items in [('nodes',ids),('edges',lines)]:
   assert set(g['MainGraph.0'].get(k,'').split(', '))==set(items)
   assert len(items)==reporting[k]
  assert g['MainGraph.0']['coordinate_system']=='world'
  net=nx.Graph();net.add_nodes_from(ids)
  for e in lines.values():
   u=e['nodeStart'];v=e['nodeEnd']
   assert u in ids and v in ids and u!=v
   net.add_edge(u,v)
  assert nx.number_connected_components(net)==reporting['components']
  for _,node in ids.items():
   if 'tag' in node:tags[node['tag']]+=1
  if reporting['graph'].startswith('gateToStand_'):
   start,=[n for n in ids.values() if n.get('isEnter')=='1']
   end,=[n for n in ids.values() if n.get('isExit')=='1']
   k=start['tag']
   assert paths[k]==end['tag'] and k not in arrivals and nx.is_connected(net)
   arrivals[k]=start['pos']
  else:
   for node in ids.values():
    if node.get('isExit')=='1':
     k=node['tag']
     assert k not in joins
     joins[k]=node['pos']
  nodes+=len(ids);edges+=len(lines)
 assert joins==arrivals and set(paths)==set(joins)
 return dict(files=len(files),nodes=nodes,edges=edges,gate_to_stand=len(paths),jetway_wait=tags['JETWAY_WAITING_SPOT'],bus_wait=tags['BUS_WAITING_SPOT'],seat_tags=tags['GATE_SEAT'])

def check_package(source,out):
 from check_airfield import check
 src=source/'Airports';dest=out/'scenery/ctu_zuuu'
 airport=src/'airport.xml'
 a=ET.parse(airport).getroot().find('Airport')
 assert a.get('ident')=='ZUUU' and Counter(n.tag for n in a)==report('facility')['counts']
 raw=airport_bgl(dest/'airport.bgl',airport)
 from weather_field import verify as check_socks
 wind=check_socks(airport,raw)
 deleted=a.find('DeleteAirport')
 assert all(deleted.get('deleteAll'+k)=='FALSE' for k in ('Approaches','Departures','Arrivals','ILSs','TerminalWaypoints'))
 rw=a.findall('Runway')
 assert {r.get('designator') for r in rw}=={'LEFT','RIGHT'}
 for r in rw:
  assert r.get('number')=='02' and len(r.findall('RunwayStart'))==2
  assert len(r.findall('Vasi'))==2 and len(r.findall('ApproachLights'))==2 and r.find('Lights') is not None
 radio=[(v.get('type'),v.get('name'),float(v.get('frequency'))) for v in a.findall('Com')]
 assert len(radio)==len(set(radio))==17
 stands=a.findall('TaxiwayParking');jets=a.findall('Jetway')
 numbers={p.get('number'):p for p in stands}
 assert len(stands)==len(numbers)==185
 refs={(p.get('name'),p.get('number'),p.get('suffix')) for p in stands if p.get('passengerAccessType')=='JETWAY'}
 matches={(j.get('gateName'),j.get('parkingNumber'),j.get('suffix')) for j in jets}
 assert refs==matches and len(refs)==len(jets)
 svc=a.findall('TaxiwayServiceStand')
 points=stands+svc+a.findall('TaxiwayPoint')
 assert set(int(q.get('index'))for q in points)==set(range(len(points)))
 sv=nx.Graph();ac=nx.Graph()
 for e in a.findall('TaxiwayPath'):
  k=sv if e.get('type') in ('VEHICLE','SERVICESTAND') else ac
  u,v=int(e.get('start')),int(e.get('end'))
  assert not k.has_edge(u,v) and u!=v
  k.add_edge(u,v)
 assert set(ac)|set(sv)==set(range(len(points))) and not set(ac)&set(sv)
 assert nx.is_connected(ac) and nx.is_connected(sv)
 assert all(sv.degree[int(q.get('index'))]==1 for q in svc)
 buses={s.get('number'):s.get('name') for s in stands if s.get('passengerAccessType')=='BUS'}
 assert {q.get('planeStandName') for q in svc if q.get('standRole')=='GATE'}==set(buses.values())
 for kind in ['BUS','RAMP']:
  at_plane={q.get('planeStandNumber'):q.get('planeStandName') for q in svc if q.get('standRole')=='PLANE' and q.get('standType')==kind}
  assert at_plane==buses
 s=report('service-audit')
 assert not s['bad_segments'] and not s['parked_vehicle_conflicts'] and set(s['routes'])==set(buses)
 aircraft=report('airfield')
 net=check(aircraft)
 assert not net['findings'] and net['points']==len(ac) and net['links']==ac.number_of_edges()
 assert {frozenset(x)for x in ac.edges}=={frozenset((e['start'],e['end'])) for e in aircraft['edges']}
 motor=report('services')
 assert {frozenset(x)for x in sv.edges}=={frozenset((e['start']+len(ac),e['end']+len(ac))) for e in motor['edges']}
 return dict(ident=a.get('ident'),windsocks=wind,runways=len(rw),starts=len(a.findall('./Runway/RunwayStart')),radio=Counter(r[0]for r in radio),
  aircraft=net,stands=Counter(p.get('passengerAccessType',p.get('type')) for p in stands),
  services=dict(positions=len(svc),roads=s['lanes'],depot_starts=s['depots'],boarding_points=s['gates'],remote_stands=s['aircraft'],length_m=motor['laneLength']),
  pavement=pavement(out,raw,a),jetways=animation(out,raw,jets),passengers=passenger_graphs(src/'navigation_graph',dest/'navigation_graph',stands))

