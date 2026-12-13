"""Render actual spherical views from the packaged Blender project; never modify the source blend."""
import bpy,sys,json,math,time
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
jobs=[
 (282,'A-Shops','T1 · 免税店和休息室','market',0),
 (4,'T2-Check','T2 · 值机大厅','hall',0),
 (102,'Gate109','109 · 廊桥与机坪','jetway',0),
 (247,'Silk','T1 · 蜀锦长廊','silkhall',0),
 (306,'Gate129','129 · 玻璃廊桥','pier',0),
 (232,'T2-Arrival','T2 · 到达商业街','noodle',0),
 (297,'Lounge','T1 · 国际休息室','cafe',0),
 (5,'T1-Check','T1 · 出发大厅','welcome',0),
 (251,'T1-Belt','T1 · 国际行李提取','belt',0),
 (69,'Cafe','112 · 咖啡吧','cafe',0),
 (286,'T2-Road','T2 · 暮色送客高架','overpass2',1),
 (173,'B-Dusk','109 · 夜间机坪','apron',1),
 (74,'Transfer','卫星厅 · 接驳通道','pier',0),
 (256,'T1-Food','T1 · 川味餐饮','noodle',0),
 (218,'T2-Belt','T2 · 20 号长转盘','claim',0),
 (104,'GateRow','T1 · B 指廊俯瞰','apron',0),
]
def render():
    day=next(s for s in bpy.data.scenes if 'Chengdu' in s.name)
    night=next(s for s in bpy.data.scenes if 'Blue hour' in s.name)
    pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.refresh_devices()
    for d in pref.devices:d.use=d.type=='OPTIX'
    catalog=[]
    selected=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    t0=time.monotonic()
    for num,key,name,stem,evening in jobs:
        s=night if evening else day
        cam=next((o for o in day.objects if o.type=='CAMERA' and o.name.startswith('%02d •'%num)),None)
        if not cam:
            print('No camera for',num,flush=True);continue
        p=cam.location.copy()
        v=cam.rotation_euler.to_quaternion() @ Vector((0,0,-1))
        pitch=round(math.degrees(math.atan2(v.z,math.hypot(v.x,v.y))),1)
        if key=='A-Shops':p.z=7.95
        if key=='T2-Check':p.z=10.20  # keep the camera above the check-in island
        if key=='GateRow':pitch=-39.5
        dest=root/'views'/('Pano19-'+key+'.jpg')
        if not dest.is_file():
            if selected and key not in selected:continue
            if not dest.parent.exists():dest.parent.mkdir(parents=True)
            data=bpy.data.cameras.new('Sphere '+key);data.type='PANO';data.panorama_type='EQUIRECTANGULAR'
            data.clip_start=.045;data.clip_end=40000
            c=bpy.data.objects.new('Sphere '+key,data);s.collection.objects.link(c)
            v.z=0;c.location=p;c.rotation_euler=v.to_track_quat('-Z','Y').to_euler();s.camera=c
            s.frame_set(175)
            s.cycles.device='GPU';s.cycles.samples=18 if not evening else 20
            s.render.resolution_percentage=100;s.render.resolution_x=4096;s.render.resolution_y=2048
            s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
            s.render.filepath=str(dest);s.render.use_persistent_data=True
            bpy.ops.render.render(write_still=True,scene=s.name)
        catalog.append(dict(file=dest.name,label=name,xyz=[round(x,3) for x in p],pitch=pitch,sound=stem))
        (root/'data/panoramas.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=1),encoding='utf8')
        print('View',key,cam.name,len(catalog),round(time.monotonic()-t0,1),flush=True)
if __name__=='__main__':render()

