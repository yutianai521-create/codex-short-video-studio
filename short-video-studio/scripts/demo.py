import subprocess as sp,sys,json
from pathlib import Path
import imageio_ffmpeg as ff
from PIL import Image,ImageDraw,ImageFont
root=Path(sys.argv[1])
root.mkdir(parents=True,exist_ok=False)
def font(n):
    for f in ('arialbd.ttf','DejaVuSans-Bold.ttf','/System/Library/Fonts/Supplemental/Arial Bold.ttf'):
        try:return ImageFont.truetype(f,n)
        except OSError:pass
    return ImageFont.load_default(size=n)
def text(x,y,s,n,col='white'):
    d.text((x,y),s,font=font(n),fill=col,anchor='lm')
def box(x,y,w,h,col,r=22):
    d.rounded_rectangle((x,y,x+w,y+h),r,col)
def ease(t):
    x=min(1,max(0,t))
    return x*x*(3-2*x)
def art(x,y):
    box(x,y,384,290,'#f0a56e')
    d.ellipse((x+225,y+25,x+325,y+125),'#ffe8a8')
    for row,c in [(111,'#ad5163'),(158,'#5b3958'),(204,'#242541')]:
        d.polygon([(x,y+row),(x+98,y+row-40),(x+241,y+row+18),(x+384,y+row-14),(x+384,y+264),(x,y+264)],fill=c)
    box(x,y+242,384,48,'#242541',14)
    text(x+22,y+266,'SUNSET   /   STUDY 01',17,'#ffe7cf')
def frame(t):
    global d
    im=Image.new('RGB',(540,960),'#131627')
    d=ImageDraw.Draw(im)
    mint='#a8f4d0'
    text(34,72,'STUDIO    /    DEMO',20,mint)
    if t<1.5:
        art(78,204-int(20*ease(t)))
        text(42,590,'A sunrise?',54)
        text(42,665,'I had other plans.',45,mint)
    elif t<6:
        y=192-int(122*ease((t-3.6)/.45))
        box(129,y,379,83,'#454375')
        text(152,y+40,'Paint a sunrise for me?',27)
        if t>=2:
            q=y+112+int(48*(1-ease((t-2)/.24)))
            box(32,q,401,80,'#2c3348')
            text(52,q+40,'I stayed for sunset instead.',25)
        if t>=2.8:
            top=y+219+int(46*(1-ease((t-2.8)/.24)))
            art(32,top)
            if 3.1<t<4.32:
                dx=int(40*(1-ease((t-3.1)/.3)))
                d.line([(462+dx,top+120),(365+dx,top+72)],mint,7)
                d.line([(397+dx,top+70),(365+dx,top+72),(382+dx,top+100)],mint,7)
        if t>=4.32:
            q=y+551+int(46*(1-ease((t-4.32)/.24)))
            box(95,q,413,86,'#454375')
            text(115,q+42,'That one goes on my wall.',26)
        box(0,0,540,150,'#131627',0)
        text(34,64,'STUDIO    /    DEMO',20,mint)
        text(34,111,'Sketchbook',28)
        box(30,836,480,77,'#2c3348',38)
        text(60,873,'Message...',24,'#bdc4d9')
    else:
        text(43,425,'See the next',52)
        text(43,497,'sketch.',60,mint)
    return im
clips=[]
for name,start,end in [('intro',0,45),('ui',45,180),('outro',180,210)]:
    file=name+'.mp4'
    proc=sp.Popen([ff.get_ffmpeg_exe(),'-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p',str(root/file)],stdin=sp.PIPE)
    for i in range(start,end):proc.stdin.write(frame(i/30).tobytes())
    proc.stdin.close()
    if proc.wait():raise SystemExit('Render failed')
    clips.append(dict(file=file,start=0,seconds=(end-start)/30))
(root/'edit.json').write_text(json.dumps(dict(clips=clips[:2],cta=clips[2],width=540,height=960),indent=2),encoding='utf8')
