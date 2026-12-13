"""Encode the Cycles camera tour. No chart captures or game footage in this reel."""
from pathlib import Path
import subprocess,json,sys
key=sys.argv[1] if len(sys.argv)>1 else 'tour'
name=sys.argv[2] if len(sys.argv)>2 else 'ZUUU-tour'
folder=Path("work")/key
mix=[]
if key=='dock013':
 from dockshow import SHOTS
 seq=[];ix=0
 for j,(zh,en,count,*_) in enumerate(SHOTS):
  seq.append(dict(name=zh if j else '双流机场 · 109 机位',en=en if j else 'ZUUU    /    BLENDER',begin=ix,end=ix+count));ix+=count
 mix=['-i','work/dock-mix.wav']
else:
 seq=json.loads(Path('data/'+key+'.json').read_bytes())
 if Path('work/'+key+'-mix.wav').exists():mix=['-i','work/'+key+'-mix.wav']
fps=24
def code(f):
 t=round(f*100/fps)
 return f'{t//360000}:{t//6000%60:02d}:{t//100%60:02d}.{t%100:02d}'
ass=r"""[Script Info]
Title: CTU / Chengdu Shuangliu
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Han,Microsoft YaHei,31,&H00FFFFFF,&H00FFFFFF,&H330F130F,&H80000000,-1,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: En,Arial,16,&H00B8E1FF,&H00FFFFFF,&H330F130F,&H80000000,-1,0,0,0,100,100,1,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
metadata=";FFMETADATA1\ntitle=Chengdu Shuangliu  •  ZUUU\ncomment=Blender Cycles | Simulation scenery model preview\n"
for i,s in enumerate(seq):
 a,b=s['begin'],s['end']
 assert i==0 or a==seq[i-1]['end']
 for f in range(a,b):assert (folder/f'{f:04d}.jpg').stat().st_size>3100,f
 metadata+=f"[CHAPTER]\nTIMEBASE=1/{fps}\nSTART={a}\nEND={b}\ntitle={s['name']}   {s['en']}\n"
 def event(z,style,fmt,msg):
  global ass
  ass+=f"Dialogue: {z},{code(a+3)},{code(min(b-2,a+65))},{style},,0,0,0,,"+r"{\fad(280,260)"+fmt+"}"+msg+'\n'
 w=max(211,60+31*len(s['name']),int(48+8.5*len(s['en'])))
 event(0,'En',r'\pos(38,600)\p1\c&H1E1309&\1a&H36&',f'm 0 0 l {w} 0 {w} 82 0 82')
 event(1,'En',r'\pos(38,600)\p1\c&H40BBFF&','m 0 0 l 4 0 4 82 0 82')
 event(2,'Han',r'\pos(59,609)',s['name'])
 event(2,'En',r'\pos(60,650)',s['en'])
if key=='dock013':
 ass+=r'Dialogue: 3,0:00:00.12,0:00:41.56,En,,0,0,0,,{\an9\pos(1246,26)\fs15\bord0.88\1c&HFFFFFF&\1a&H2D&\3a&H95&\fad(400,500)}CTU    /    109    •    BLENDER'+'\n'
Path('work/titles.ass').write_text(ass,encoding='utf-8-sig')
Path('work/chapters.txt').write_text(metadata,encoding='utf8')
subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-framerate',str(fps),'-i',str(folder/'%04d.jpg'),'-i','work/chapters.txt',*mix,'-map','0:v:0',*(['-map','2:a:0','-c:a','aac','-b:a','192k','-ar','48000'] if mix else []),'-map_metadata','1','-map_chapters','1','-vf','subtitles=work/titles.ass,fade=in:0:12,fade=out:'+str(seq[-1]['end']-15)+':15,scale=out_color_matrix=bt709','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','17','-threads','10','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart','views/'+name+'.mp4'],check=True)
print('Cycles tour',len(seq),'chapters',seq[-1]['end']/fps,'s')

