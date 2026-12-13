// Replay the compiled airport module. Only simulator I/O is stubbed.
// Do not install a JS runtime with the scenery.
const fs=require("node:fs"),strict=require('node:assert/strict'),crypto=require('node:crypto')
const file=fs.readFileSync("work/guidance/ctu_airport.wasm")
const data=JSON.parse(fs.readFileSync("work/guidance/gates.json"))
const wasm=new WebAssembly.Module(file)
// Enforce the actual simulator interface before any synthetic I/O is installed.
// A permissive host can otherwise hide a runtime ERR_UNKNOWN_BLANK_IMPORT.
const imports=WebAssembly.Module.imports(wasm).map(s=>s.module+'.'+s.name).sort()
strict.deepEqual(imports,['env.fsVarsGetUnitId','env.fsVarsGetAVarId','env.fsVarsRegisterLVar',
 'env.fsVarsAVarGet','env.fsVarsLVarSet','wasi_snapshot_preview1.commit_pages'].sort(),
 'Unexpected airport WASM imports, inspect before packaging')
const a=[],names=[],units=[],written={},v={}
let instance,reads=0
const memory=()=>instance.exports.memory.buffer
const text=(p)=>{const s=Buffer.from(memory(),p,128);return s.toString("ascii",0,s.indexOf(0))}
const id=(t,v)=>{if(!t.includes(v))t.push(v);return t.indexOf(v)+1}
const expectedUnits=['degrees','degrees','degrees','bool','knots']
const env={
 fsVarsGetUnitId:p=>id(units,text(p)),fsVarsGetAVarId:p=>id(a,text(p)),
 fsVarsRegisterLVar:p=>id(names,text(p)),
 fsVarsAVarGet:(k,u,z,ptr,obj)=>{
  strict.equal(obj,0)
  strict.equal(units[u-1],expectedUnits[k-1])
  const val=v[a[k-1]]
  reads++
  if(val===undefined)return 2
  new DataView(memory()).setFloat64(ptr,val,true)
  return 0
 },
 fsVarsLVarSet:(k,u,x)=>{
  strict.equal(units[u-1],'number')
  strict.match(names[k-1],/^CTU_ZUUU_/)
  written[names[k-1].slice(9)]=x
  return 0
 }
}
instance=new WebAssembly.Instance(wasm,{env,wasi_snapshot_preview1:{commit_pages:()=>0}})
const api=instance.exports
api.__wasm_call_ctors()
const ptr=api.malloc(32)
Buffer.from(memory(),ptr,18).write("ZUUU\0")
strict.equal(api.AirportInit(ptr),1)
strict.equal(written.GATE,0)
strict.deepEqual(a,["PLANE LATITUDE","PLANE LONGITUDE","PLANE HEADING DEGREES TRUE","SIM ON GROUND","GROUND VELOCITY"])
let checkCount=0
const states=new Set()
function at(g,dist,cross=0,yaw=0,vk=3,down=1,dt=.11){
 const {lat,lon,east,north,forward_e:x,forward_n:y,heading}=g
 v[a[0]]=lat+(-y*dist-x*cross)/north
 v[a[1]]=lon+(-x*dist+y*cross)/east
 v[a[2]]=(heading+yaw+360)%360
 v[a[3]]=down
 v[a[4]]=vk
 strict.equal(api.AirportUpdate(ptr,dt),1)
 checkCount++
 states.add(written.STATUS)
 return {...written}
}
function expect(s,gate,state){
 strict.equal(s.GATE,gate,"wanted "+gate+" found "+s.GATE+" "+JSON.stringify(s))
 strict.equal(s.STATUS,state)
}
for(const g of data){
 const n=g.number
 expect(at(g,120,0,0,3,0),0,0)
 for(const d of [64,38.63,24.42,12.67,6.35,4.33,1.93,.77]){
  const s=at(g,d,0,0,d<10?1:3)
  expect(s,n,d<6.51?2:1)
  strict.equal(s.DECIMETRES,Math.round(d*10))
  strict.equal(s.OFFSET,0)
 }
 for(const offset of [-.73,.93]){
  const s=at(g,8.5,offset)
  expect(s,n,1);strict.equal(s.OFFSET,Math.sign(offset))
 }
 expect(at(g,5,2.24),n,6)
 expect(at(g,.24,0,0,.54),n,3)
 expect(at(g,0,0,0,0),n,4)
 expect(at(g,-1.33,0,0,.78),n,5)
 expect(at(g,3.124,0,0,23),0,0)
 // A side approach may be another bay. It must never light the wrong strip here.
 for(const yaw of [-90,90,180])strict.notEqual(at(g,10,0,yaw).GATE,n)
 expect(at(g,22,0,0,7,0),0,0)
}
const g=data.find(q=>q.number===109)
const data109={left:at(g,23.4,.62),right:at(g,15.5,-.63),slow:at(g,4.3),stop:at(g,.21,0,0,.53),ok:at(g,0,0,0,0),over:at(g,-1.2)}
fs.writeFileSync('work/guidance/109.json',JSON.stringify(data109))
// 16 s centreline visualisation, from +0.93 m pilot-right, smooth deceleration.
// These samples drive both the Blender source and the annotated review film.
expect(at(g,19.218,.93,0,3.59),109,1)
const replay=[]
for(let k=0;k<384;k++){
 const t=k/24,u=Math.min(Math.max((t-7)/6.75,0),1),v=Math.min(t/8.5,1)
 const rate=1.8465*(1-u)
 const dist=.061+1.8465*(Math.max(0,7-t)+.5*6.75*(1-u)**2)
 const cross=.93*(1-v*v*(3-2*v)),dx=-.93*6*v*(1-v)/8.5
 const yaw=Math.atan2(dx,Math.max(rate,.0001))*180/Math.PI
 const speed=Math.hypot(rate,dx)*1.94384449
 const state=at(g,dist,cross,yaw,speed,1,1/24)
 strict.equal(state.GATE,109)
 replay.push({frame:k+1,dist,cross,yaw,speed,...state})
}
strict.deepEqual([...new Set(replay.map(d=>d.STATUS))].sort(),[1,2,3,4])
fs.writeFileSync('work/guidance/approach109.json',JSON.stringify(replay))
expect(at(g,1),109,2)
const before=reads
api.AirportUpdate(ptr,.003)
strict.equal(before,reads)
v[a[1]]=NaN
api.AirportUpdate(ptr,.11)
strict.equal(written.GATE,0)
at(g,3,0,0,2,1,2.13)
expect(at(g,2),109,2)
strict.equal(api.AirportKill(ptr),1)
strict.equal(written.GATE,0)
api.free(ptr)
const summary={binary_sha256:crypto.createHash('sha256').update(file).digest('hex'),bytes:file.length,imports,stands:data.length,positions:checkCount,states:[...states].sort(),variables:a,local:names,input_errors_blank:true,airport_unload_blank:true,live:false}
fs.writeFileSync('data/guidance-replay.json',JSON.stringify(summary,null,2))
console.log('Airport callbacks',summary.stands,'gates',summary.positions,'samples',summary.states,'in WASM with synthetic inputs')
