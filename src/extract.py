"""Extract OpenStreetMap features in the CTU study area. Input Geofabrik Sichuan PBF."""
import osmium, json,collections,sys
p=osmium.FileProcessor('work/sichuan.osm.pbf').with_locations().with_filter(osmium.filter.KeyFilter('aeroway','building','building:part','highway','man_made','amenity','natural','landuse','waterway','railway','bridge'))
print(p.header.get('osmosis_replication_timestamp'))
features=[]
for e in p:
    if not e.is_way() and not e.is_node(): continue
    if not e.tags: continue
    n=e if e.is_node() else e.nodes[0]
    if not n.location.valid() or not (103.916<n.lon<103.988 and 30.508<n.lat<30.613): continue
    d=dict(e.tags)
    if not any(k in d for k in ('aeroway','building','building:part','highway','man_made','amenity','natural','landuse','waterway','railway','bridge','power')): continue
    l=[(t.lon,t.lat) for t in e.nodes] if e.is_way() else [(n.lon,n.lat)]
    features.append([e.id,d,l])
print(len(features),collections.Counter(t.get('aeroway') for i,t,l in features))
json.dump(features,open('work/osmfull.json','w',encoding='utf8'),ensure_ascii=False)

