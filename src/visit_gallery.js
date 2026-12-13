// Optional resources local to the visitor guide. No simulator or network connection.
const detail=by('detail'),dataBox=by('dialogData')
const btn=(name,fn,cls)=>{let b=el('button',name,cls);b.onclick=fn;return b}
let taxi=null,cleanup=()=>{},albumKey=null
function pauseAll(){for(let a of document.querySelectorAll('audio'))a.pause()}
document.addEventListener('play',e=>{if(e.target.tagName==='AUDIO')for(let a of document.querySelectorAll('audio'))if(a!==e.target)a.pause()},true)
function retire(){cleanup();cleanup=()=>{};albumKey=null;dataBox.replaceChildren();detail.classList.remove('album')}
detail.addEventListener('close',retire)
function chooseAlbum(){
 retire();pauseAll();detail.classList.add('album')
 if(!detail.open)detail.showModal()
 detail.scrollTop=0
}
function jumpToPlace(p){if(detail.open)detail.close();browse(p.k);show(p)}
function mediaPlayer(file,caption){let node=el('audio');node.setAttribute('aria-label',caption);node.title=caption;node.src=file;node.preload='metadata';node.controls=true;return node}
function album(initial){
 chooseAlbum()
 let groups=D.photos.filter(g=>g[2].length)
 let index=Math.max(0,groups.findIndex(g=>g[2].some(x=>x[0]===initial))),pos=Math.max(0,groups[index][2].findIndex(x=>x[0]===initial))
 let top=el('div',undefined,'topline'),stage=el('div',undefined,'stage'),foot=el('div',undefined,'footline'),image=el('img'),seq=el('span','','seq')
 top.append(el('label','ZUUU   /   0.19'))
 let tabs=groups.map(([t],i)=>btn(t,()=>{index=i;pos=0;display()}))
 top.append(...tabs);stage.append(image,seq)
 function next(delta){
  pos+=delta
  if(pos===groups[index][2].length){index=(index+1)%groups.length;pos=0}
  if(pos<0){index=(index+groups.length-1)%groups.length;pos=groups[index][2].length-1}
  display()
 }
 let nav=el('div',undefined,'bottomNav')
 nav.append(btn('← 上一张',()=>next(-1)),btn('下一张 →',()=>next(1)))
 let mix='',sound=null
 function display(){
  const [section,a,files]=groups[index],[file,caption]=files[pos]
  image.src='views/'+file;image.alt=caption
  seq.textContent=(pos+1)+' / '+files.length
  tabs.forEach((v,i)=>{v.classList.toggle('on',i===index);v.setAttribute('aria-pressed',i===index)})
  if(a!==mix){if(sound)sound.pause();sound=a?mediaPlayer('views/'+a+'.mp3',section+' · 试听混音'):null;mix=a}
  foot.replaceChildren(el('div',caption,'title'),link('views/'+file,'看原图 ↗'),nav)
  if(sound)foot.append(sound)
  const k=panoForPhoto[file]
  if(k&&D.pan.some(p=>p.file===k))foot.append(btn('360° 环看',()=>sphere(k)))
 }
 dataBox.append(top,stage,foot);display()
 albumKey=e=>{if(e.key==='ArrowLeft')next(-1);if(e.key==='ArrowRight')next(1)}
}
by('gallery').onclick=()=>album()
const panoForPhoto={'RT18-DFEntire.png':'Pano19-A-Shops.jpg','RT18-DFStore.png':'Pano19-A-Shops.jpg','RT18-DFWine.png':'Pano19-A-Shops.jpg','Visit19-Checkin.png':'Pano19-T2-Check.jpg','Visit19-Apron109.png':'Pano19-Gate109.jpg','NightDock17-See109.png':'Pano19-B-Dusk.jpg','RT16-SilkHall.png':'Pano19-Silk.jpg','RT19-Walk129.png':'Pano19-Gate129.jpg','RT15-AtA.png':'Pano19-T2-Arrival.jpg','RT15-Noodles.png':'Pano19-T2-Arrival.jpg','RT19-DFDining.png':'Pano19-Lounge.jpg','Lounge19-DFTable.png':'Pano19-Lounge.jpg','Visit19-Wave.png':'Pano19-T1-Check.jpg','RT16-IntCases.png':'Pano19-T1-Belt.jpg','RT12-B112Coffee.png':'Pano19-Cafe.jpg','NightDrive19-High2.png':'Pano19-T2-Road.jpg','NightVisit19-RampB.png':'Pano19-B-Dusk.jpg','Visit19-SatEntry.png':'Pano19-Transfer.jpg','RT16-Feng.png':'Pano19-T1-Food.jpg','RT15-BeltL.png':'Pano19-T2-Belt.jpg'}
function taxiTools(box,p){
 const g=el('div',undefined,'tracks'),note=el('small','选跑道端查看到等待点的连通路径。仅供地景核对。')
 for(let end of ['02L','20R','02R','20L']){
  let v=btn(end,()=>drawTaxi(p,end),taxi?.end===end?'on':'')
  v.title='预览 '+end+' 等待点';v.setAttribute('aria-pressed',taxi?.end===end);g.append(v)
 }
 box.append(g,note)
}
function fitTaxi(){
 const p=taxi.line,X=p.map(a=>a[0]),Y=p.map(a=>a[1])
 const mid=a=>(Math.min(...a)+Math.max(...a))/2,rng=a=>Math.max(...a)-Math.min(...a)
 C=[mid(X),mid(Y)]
 let available=H-110-by('info').offsetHeight
 let side=wide&&W>=825&&available<H*.45
 let aw=side?W-460:W-105,ah=side?H-175:Math.max(72,available-65)
 S=LIM(Math.min(aw/(wide?rng(Y):rng(X)),ah/(wide?rng(X):rng(Y))),.015,4.2)
 move(side?180:-12,side?0:-by('info').offsetHeight*.5)
}
function drawTaxi(p,end){
 const [threshold,tree,distances,names]=D.taxi[end]
 let pos=p.idx,a=[]
 while(pos!==-1&&a.length<D.pts.length){a.push(D.pts[pos]);if(pos===threshold)break;pos=tree[pos]}
 if(pos!==threshold)throw Error('No connected waiting point')
 let box=by('info')
 taxi={end,line:a,stand:p}
 let close=btn('×',()=>{closeInfo();paint()},'close');close.setAttribute('aria-label','关闭详情')
 let label=el('h2',p.ids+' → '+end+' 等待点')
 const row=el('div',undefined,'coor')
 row.append(el('span',distances[p.ids].toLocaleString('zh-CN')+' m'),btn('返回机位',()=>show(p)))
 box.replaceChildren(close,el('div','滑行道连通性  /  MSFS 2024','code'),label,el('p',names[p.ids].join('  ·  ')||'机坪连接道','routeNames'),row)
 taxiTools(box,p);box.lastChild.textContent='按模型中心线距离计算。未考虑转弯半径、单行限制及 ATC 调度，仅用于模拟器地景检查。'
 box.scrollTop=0;fitTaxi();paint()
}
function traceTaxi(){
 let p=taxi.line,tail=screen(p.at(-1))
 line(p,'#0a1d28',7);line(p,'#ffbc52',3.7)
 dot(...screen(p[0]),6,'#ffd087','#142c31')
 dot(...tail,7,'#ff7762','#182832')
 label(taxi.end+' 等待点',tail[0],tail[1]-20,13,'#fff1cc',650,true)
}
document.addEventListener('keydown',e=>{
 if(!detail.open||!albumKey||['AUDIO','SELECT'].includes(e.target.tagName))return
 if(['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','+','-','='].includes(e.key)){e.preventDefault();albumKey(e)}
})

// Render one equirectangular Blender image as a rectilinear camera. The JPEG is
// embedded so Chrome file:// needs neither web access nor relaxed file security.
function viewer(canvas){
 let gl=canvas.getContext('webgl',{antialias:false,preserveDrawingBuffer:true,alpha:false})
 if(!gl)return flatViewer(canvas)
 const program=gl.createProgram()
 function compile(t,code){let s=gl.createShader(t);gl.shaderSource(s,code);gl.compileShader(s)
  if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s))
  gl.attachShader(program,s);gl.deleteShader(s)
 }
 compile(gl.VERTEX_SHADER,'attribute vec2 a;varying vec2 uv;void main(){uv=a;gl_Position=vec4(a,0.0,1.0);}')
 compile(gl.FRAGMENT_SHADER,'precision highp float;varying vec2 uv;uniform sampler2D img;uniform vec4 angles;void main(){vec2 p=uv*vec2(angles.z,angles.w);float a=angles.y;float s=sin(a),c=cos(a);vec3 v=normalize(vec3(p.x,p.y*c+s,c-p.y*s));float u=(atan(v.x,v.z)+angles.x)*0.159154943+0.5;float t=0.5-asin(clamp(v.y,-1.0,1.0))*0.318309886;gl_FragColor=texture2D(img,vec2(u,t));}')
 gl.linkProgram(program);gl.useProgram(program)
 const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer)
 gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW)
 let xy=gl.getAttribLocation(program,'a');gl.vertexAttribPointer(xy,2,gl.FLOAT,false,0,0);gl.enableVertexAttribArray(xy)
 const param=gl.getUniformLocation(program,'angles'),tex=gl.createTexture()
 gl.bindTexture(gl.TEXTURE_2D,tex)
 for(let [k,v]of [[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR],[gl.TEXTURE_WRAP_S,gl.REPEAT],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v)
 return {
  set(im){gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D)},
  draw(y,p,z){let k=Math.min(devicePixelRatio,2200/canvas.clientWidth,1800/canvas.clientHeight)
   let x=Math.max(1,Math.round(canvas.clientWidth*k)),h=Math.max(1,Math.round(canvas.clientHeight*k))
   if(canvas.width!==x||canvas.height!==h){canvas.width=x;canvas.height=h}
   gl.viewport(0,0,x,h);gl.uniform4f(param,y,p,z*x/h,z);gl.drawArrays(gl.TRIANGLES,0,3)},
  free(){gl.deleteBuffer(buffer);gl.deleteTexture(tex);gl.deleteProgram(program);gl.getExtension('WEBGL_lose_context')?.loseContext()}
 }
}
function flatViewer(canvas){
 const ctx=canvas.getContext('2d',{alpha:false})
 let pixels,w,h
 return {
  set(image){let buffer=document.createElement('canvas');buffer.width=w=image.naturalWidth;buffer.height=h=image.naturalHeight;let t=buffer.getContext('2d');t.drawImage(image,0,0);pixels=new Uint32Array(t.getImageData(0,0,w,h).data.buffer)},
  draw(y,p,z){
   let a=canvas.width=Math.max(2,Math.min(canvas.clientWidth,1024)),b=canvas.height=Math.max(2,Math.round(a*canvas.clientHeight/canvas.clientWidth))
   let frame=ctx.createImageData(a,b),out=new Uint32Array(frame.data.buffer),c=Math.cos(p),s=Math.sin(p)
   for(let j=0;j<b;j++){
    let v=(1-2*(j+.5)/b)*z,Y=v*c+s,Z=c-v*s
    for(let i=0;i<a;i++){
     let X=(2*i+1-a)*z/b
     let u=(Math.atan2(X,Z)+y)/(2*pi)+.5,t=.5-Math.atan2(Y,Math.sqrt(X*X+Z*Z))/pi
     out[j*a+i]=pixels[Math.min(h-1,Math.floor(t*h))*w+Math.floor((u-Math.floor(u))*w)]
    }
   }
   ctx.putImageData(frame,0,0)
  },free(){pixels=null}
 }
}
function sphere(start){
 if(!D.pan.length){album();return}
 chooseAlbum()
 let list=D.pan,i=Math.max(0,list.findIndex(s=>s.file===start)),top=el('div',undefined,'topline'),stage=el('div',undefined,'stage'),foot=el('div',undefined,'footline')
 let sel=el('select'),canvas=el('canvas'),seq=el('span','','seq'),notice=el('output','正在打开全景…')
 sel.setAttribute('aria-label','全景位置');canvas.tabIndex=0;canvas.setAttribute('aria-label','拖动或按方向键环看，滚轮或加减键变焦')
 list.forEach((s,k)=>sel.append(new Option(s.label,k)))
 sel.onchange=()=>loadAt(+sel.value)
 top.append(el('label','ZUUU   /   360°'),sel,el('span','拖动环看 · 滚轮缩放 · 下方可试听','tips'))
 stage.append(canvas,seq,notice);dataBox.append(top,stage,foot)
 let yaw=0,tilt=0,fov=65,holding,queued,closed=false,photo,ready=false
 const view=viewer(canvas)
 function draw(){if(!queued&&ready&&!closed){queued=requestAnimationFrame(()=>{queued=null;if(ready&&!closed)view.draw(yaw,tilt,Math.tan(fov*pi/360))})}}
 function reset(){yaw=0;tilt=list[i].pitch*pi/180;fov=62;draw()}
 function zoomBy(d){fov=LIM(fov+d,24,94);draw()}
 function pan(y,p){yaw=(yaw+y)%(2*pi);tilt=LIM(tilt+p,-1.545,1.545);draw()}
 let obs=new ResizeObserver(draw);obs.observe(canvas)
 cleanup=()=>{closed=true;obs.disconnect();cancelAnimationFrame(queued);view.free();if(photo)photo.onload=null}
 function loadAt(k){
  i=(k+list.length)%list.length;sel.selectedIndex=i;pauseAll();ready=false
  let s=list[i];reset();seq.textContent='360°  /  '+(i+1)+' · '+list.length;notice.textContent='正在打开全景…'
  let asset=photo=new Image()
  asset.onload=()=>{if(closed||asset!==photo)return;view.set(asset);notice.textContent='';ready=true;draw()}
  asset.onerror=()=>notice.textContent='该全景未能加载'
  asset.src=s.data
  let nav=el('div',undefined,'bottomNav')
  nav.append(btn('← 上一处',()=>loadAt(i-1)),btn('下一处 →',()=>loadAt(i+1)),btn('−',()=>zoomBy(8)),btn('+',()=>zoomBy(-8)),btn('复位',reset))
  foot.replaceChildren(nav,el('span',D.stems[s.sound]+' · 分轨试听','title'),mediaPlayer('assets/ambience/'+s.sound+'.wav',D.stems[s.sound]),btn('地图定位',()=>jumpToPlace(places.find(p=>p.pan===s.file))))
 }
 canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);holding=[e.clientX,e.clientY];canvas.style.cursor='grabbing'}
 canvas.onpointermove=e=>{if(!holding)return;let k=fov*pi/180/canvas.clientHeight;pan((holding[0]-e.clientX)*k,(e.clientY-holding[1])*k);holding=[e.clientX,e.clientY]}
 canvas.onpointercancel=canvas.onpointerup=()=>{holding=null;canvas.style.cursor='grab'}
 canvas.onwheel=e=>{e.preventDefault();zoomBy(e.deltaY*.044)}
 canvas.ondblclick=reset
 albumKey=e=>{let k=e.key;if(k==='+'||k==='=')zoomBy(-6);else if(k==='-')zoomBy(6);else pan(({ArrowLeft:-.15,ArrowRight:.15})[k]||0,({ArrowUp:.11,ArrowDown:-.11})[k]||0)}
 loadAt(i)
}
by('sphere').onclick=()=>sphere()
by('sphere').hidden=!D.pan.length
