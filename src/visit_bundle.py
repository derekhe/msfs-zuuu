"""Portable companion. Include exactly the visitor's media and no game or reference files."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZIP_STORED
import hashlib,json

def media(plan):
    files=set()
    for obj in plan['p']:
        for key in ('film','im'):
            if obj.get(key):files.add('views/'+obj[key])
        for sn in obj.get('aud',[]):files.add('assets/ambience/'+sn+'.wav')
    for loc in plan['pan']:files.add('assets/ambience/'+loc['sound']+'.wav')
    for label,sound,rows in plan['photos']:
        if sound:files.add('views/'+sound+'.mp3')
        for name,_ in rows:files.add('views/'+name)
    for film,cover in [('109-Guidance','NightDock17-See109'),('109','Showcase109'),('T1-Arrivals','RT16-SilkHall'),('T2-Arrivals','RT15-BeltL')]:
        files|={'views/ZUUU-'+film+'.mp4','views/'+cover+'.png'}
    for f in files:
        assert not Path(f).is_absolute() and '..' not in Path(f).parts
        assert Path(f).is_file() and Path(f).stat().st_size>500,f
    return files

def write(plan):
    selected=media(plan)
    destination=Path('ZUUU-Guide.zip')
    readme=Path('README.md').read_text(encoding='utf8').split('## 先看成果')[0]
    readme=readme.split('## 0.19.0')[0]+'## 0.19.0 离线导览\n\n[打开导览](ZUUU-Guide.html)\n\n在浏览器'+readme.split('在浏览器',1)[1]
    readme=readme.replace('这是一套供个人飞行模拟使用的 Blender 工程和 Microsoft Flight Simulator 2024 原生机场地景。','这里是 Microsoft Flight Simulator 2024 双流机场地景的独立预览包。')
    readme+='\n\n这是配套的离线导览包。仅需把压缩包完整解压，双击 ZUUU-Guide.html。请勿放入 Community。游戏地景另存于 ZUUU-MSFS2024.zip。\n\n地理数据包含 © OpenStreetMap contributors，按 ODbL 1.0 提供。详见 [资料索引](REFERENCES.md)。\n'
    checks={}
    def add(out,name,raw):
        checks[name]=hashlib.sha256(raw).hexdigest()
        out.writestr('ZUUU-Guide/'+name,raw,compress_type=ZIP_DEFLATED if name.endswith(('.html','.md','.wav')) else ZIP_STORED,compresslevel=2)
    tmp=destination.with_suffix('.creating')
    with ZipFile(tmp,'w') as z:
        add(z,'README.md',readme.encode())
        for path in ['ZUUU-Guide.html','REFERENCES.md']+sorted(selected):add(z,path,Path(path).read_bytes())
        z.writestr('ZUUU-Guide/SHA256SUMS.txt',''.join(h+'  '+n+'\n' for n,h in checks.items()))
    with ZipFile(tmp) as z:
        for name,h in checks.items():
            assert hashlib.sha256(z.read('ZUUU-Guide/'+name)).hexdigest()==h,name
        total=len(z.namelist())
    tmp.replace(destination)
    with destination.open('rb') as f:
        h=hashlib.sha256()
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
        checksum=h.hexdigest()
    stats=dict(archive=destination.name,files=total,bytes=destination.stat().st_size,sha256=checksum,
               panoramas=len(plan['pan']),pictures=sum(len(p[2])for p in plan['photos']),video=sum(n.endswith('.mp4')for n in selected),wav=sum(n.endswith('.wav') for n in selected),
               audio_samples=sum(n.endswith('.mp3')for n in selected),routes=4*len(plan['taxi']['02L'][2]),sources='Blender and MSFS package inputs, offline')
    Path('data/guide-delivery.json').write_text(json.dumps(stats,indent=2))
    print(stats)
