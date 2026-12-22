from pathlib import Path
import sys,json,subprocess as sp,imageio_ffmpeg as ff
p=Path(sys.argv[1]).resolve()
cfg=json.loads(p.read_text(encoding='utf-8-sig'))
w,h=int(cfg.get('width',1080)),int(cfg.get('height',1920))
exe=ff.get_ffmpeg_exe()
def render(clips,label):
    out=p.parent/(label+'.mp4')
    if out.exists():raise FileExistsError(out)
    args=[exe,'-v','error','-xerror','-n']
    graph=[]
    total=0
    for i,c in enumerate(clips):
        n=round(float(c['seconds'])*30)
        if n<1:raise ValueError(c)
        total+=n
        args+=['-ss',str(float(c.get('start',0))),'-t',str(n/30),'-i',str(p.parent/c['file'])]
        graph.append(f'[{i}:v]fps=30,scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,format=yuv420p,setpts=PTS-STARTPTS[v{i}]')
    graph.append(''.join(f'[v{i}]' for i in range(len(clips)))+f'concat=n={len(clips)}:v=1:a=0[out]')
    audio=['-an']
    if cfg.get('music'):
        args+=['-ss',str(float(cfg.get('music_start',0))),'-i',str(p.parent/cfg['music'])]
        audio=['-map',f'{len(clips)}:a:0','-c:a','aac','-af',f'afade=t=out:st={max(0,total/30-.3)}:d=0.3','-shortest']
    sp.run(args+['-filter_complex',';'.join(graph),'-map','[out]',*audio,'-t',str(total/30),'-c:v','libx264','-preset','veryfast','-crf','16','-movflags','+faststart',str(out)],check=True)
    report=sp.check_output([exe,'-v','error','-xerror','-i',str(out),'-progress','pipe:1','-f','null','-'],text=True)
    count=int([l.split('=')[1] for l in report.splitlines() if l.startswith('frame=')][-1])
    if abs(count-total)>1:raise ValueError(f'Check source lengths. Expected {total} frames, got {count}')
    print(out,count)
render(cfg['clips'],'main')
if cfg.get('cta'):render(cfg['clips']+[cfg['cta']],'with-cta')
