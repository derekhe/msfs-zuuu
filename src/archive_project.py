"""Editable project and SDK inputs. Does not collect account state, scratch material, compiled Community output or private charts."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZIP_STORED
import hashlib,json,os
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
os.chdir(root)
version=ET.parse('MSFS/PackageDefinitions/ctu-scenery-zuuu-shuangliu.xml').getroot().get('Version')
prefix='ZUUU-'+version+'/'
out=Path('ZUUU-Project-'+version+'.zip')
pending=out.with_suffix('.creating')
def paths():
    for p in ('MSFS/ZUUU.xml','ZUUU.blend','ZUUU-109.blend','BUILD.md','REFERENCES.md','README.md'):
        yield Path(p)
    for directory,types in {
        'src':'.py .js .cjs .ps1 .cpp .css .html',
        'data':'.json .geojson .txt','assets/boards':'.png','assets/voice':'.wav','assets/ambience':'.wav',
        'MSFS/PackageSources':'.gltf .bin .xml .cfg .material .png .flags .wasm .wav',
        'MSFS/PackageDefinitions':'.jpg .png .xml'
    }.items():
        for p in sorted(Path(directory).rglob('*')):
            if p.name in ['panoramas.json','guide-delivery.json','project-delivery.json']:continue
            if p.is_file() and p.suffix.lower() in types.split():
                assert root in p.resolve().parents and not p.is_symlink()
                yield p

note="""成都双流国际机场 · ZUUU  %s
本压缩包用于本地编辑和继续开发，请先完整解压到短路径，例如 D:\\ZUUU。不要把这个压缩包放到 Community。

直接在 Blender 5.2 LTS 中打开 ZUUU.blend。另有 ZUUU-109.blend 供查看早期廊桥对接测试。
通过 MSFS 2024 SDK 的项目编辑器打开 MSFS/ZUUU.xml，已经附带 PackageDefinitions 和 PackageSources。
README.md 介绍当前地景。BUILD.md 说明重新生成所用环境，开发脚本会覆盖生成件，请先复制再改。
此包不含 Windows 字体、Python 环境、SDK、模拟器、网站缓存或导航订阅原图。
README 中的预览链接对应单独的 ZUUU-Guide.zip。将其中 views 目录复制到此处同级目录可恢复缺少的短片和图集。球面图可以从主工程重新生成。
直接安装请使用单独的 ZUUU-MSFS2024.zip。切勿同时安装多个版本。
仅限模拟。地图数据 © OpenStreetMap contributors，详见 REFERENCES.md。
"""%version
digests=[]
with ZipFile(pending,'w',allowZip64=True) as z:
    z.writestr(prefix+'开始阅读.txt',note.encode('utf-8-sig'))
    for path in paths():
        name=path.as_posix()
        comp=ZIP_STORED if path.suffix.lower() in ('.blend','.png','.jpg')else ZIP_DEFLATED
        h=hashlib.sha256()
        info=__import__('zipfile').ZipInfo.from_file(path,prefix+name)
        info.compress_type=comp
        if comp==ZIP_DEFLATED:info._compresslevel=2
        with path.open('rb')as inp,z.open(info,'w')as f:
            for chunk in iter(lambda:inp.read(1024*1024),b''):
                h.update(chunk);f.write(chunk)
        digests.append((name,h.hexdigest()))
        if len(digests)%500==0:print('Added',len(digests),flush=True)
    z.writestr(prefix+'SHA256SUMS.txt',''.join(h+'  '+name+'\n'for name,h in digests))
with ZipFile(pending) as z:
    assert z.testzip() is None
    assert len(z.namelist())==len(digests)+2
    assert z.getinfo(prefix+'MSFS/ZUUU.xml').file_size>0
    assert z.getinfo(prefix+'ZUUU.blend').file_size>0
    entries=len(z.namelist())
pending.replace(out)
h=hashlib.sha256()
with out.open('rb')as f:
    for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
stats=dict(archive=out.name,bytes=out.stat().st_size,files=entries,sha256=h.hexdigest(),version=version)
Path('data/project-delivery.json').write_text(json.dumps(stats,indent=2))
print(stats)
