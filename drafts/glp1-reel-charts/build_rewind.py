import os, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont
REPO="/home/user/firstrepo"; OUT=f"{REPO}/drafts/glp1-reel-charts"
SERIF=f"{REPO}/reference-articles/DMSerifDisplay-Regular.ttf"; SANS=f"{REPO}/carousel/creative-director-exits/fonts/Questrial.ttf"
W,H,FPS=1080,1920,30; DUR=3.6
PINK=(214,68,122); BG=(247,246,244); BLACK=(17,17,17)
T="/tmp/claude-0/s/399049307632/scratchpad/rw/f"
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def frame(t):
    im=Image.new("RGBA",(W,H),(0,0,0,0))
    a=ease(t/0.25)*(1-ease((t-3.2)/0.35))
    if a<=0: return im
    s=0.85+0.15*ease(t/0.25)
    pw,ph=int(560*s),int(180*s); x0,y0=540-pw//2,330-ph//2
    pill=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(pill)
    d.rounded_rectangle([x0,y0,x0+pw,y0+ph],radius=ph//2,fill=BG+(255,))
    # rewind icon, flickers while the year runs back
    on = not (0.35<t<1.5 and int(t*8)%2)
    ix,iy=x0+int(70*s),y0+ph//2; z=int(34*s)
    if on:
        for k in range(2):
            ox=ix+k*int(44*s)
            d.polygon([(ox,iy),(ox+z*1.3,iy-z),(ox+z*1.3,iy+z)],fill=PINK)
    # year text layer, masked to the pill
    txt=Image.new("RGBA",(W,H),(0,0,0,0)); td=ImageDraw.Draw(txt)
    f=ImageFont.truetype(SERIF,int(112*s)); tx=x0+int(230*s)
    years=[2026,2025,2024]; steps=[(0.45,0.9),(0.95,1.4)]
    cy=y0+ph//2-int(70*s)
    cur=2026; nxt=None; pr=0
    for i,(a0,a1) in enumerate(steps):
        if t>=a1: cur=years[i+1]
        elif t>=a0: cur=years[i]; nxt=years[i+1]; pr=ease((t-a0)/(a1-a0))
    if nxt is None: td.text((tx,cy),str(cur),font=f,fill=BLACK+(255,))
    else:
        off=int(ph*pr)
        td.text((tx,cy+off),str(cur),font=f,fill=BLACK+(int(255*(1-pr)),))
        td.text((tx,cy-ph+off),str(nxt),font=f,fill=BLACK+(int(255*pr),))
    mask=Image.new("L",(W,H),0); ImageDraw.Draw(mask).rounded_rectangle([x0,y0,x0+pw,y0+ph],radius=ph//2,fill=255)
    pill.paste(txt,(0,0),Image.composite(txt,Image.new("RGBA",(W,H)),mask).split()[3])
    al=pill.split()[3].point(lambda v:int(v*a)); pill.putalpha(al)
    return pill
if os.path.exists(T): shutil.rmtree(T)
os.makedirs(T)
for i in range(int(DUR*FPS)):
    frame(i/FPS).save(f"{T}/{i:04d}.png")
subprocess.run(["ffmpeg","-y","-loglevel","error","-r",str(FPS),"-i",f"{T}/%04d.png","-c:v","prores_ks","-profile:v","4444","-pix_fmt","yuva444p10le",f"{OUT}/00-rewind-2026-to-2024-transparent.mov"],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-r",str(FPS),"-i",f"{T}/%04d.png","-c:v","libvpx-vp9","-pix_fmt","yuva420p","-b:v","2M",f"{OUT}/00-rewind-2026-to-2024-transparent.webm"],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i",f"color=c=0x00FF00:s={W}x{H}:r={FPS}:d={DUR}","-r",str(FPS),"-i",f"{T}/%04d.png","-filter_complex","[0][1]overlay=format=auto","-c:v","libx264","-pix_fmt","yuv420p","-crf","16",f"{OUT}/00-rewind-2026-to-2024-greenscreen.mp4"],check=True)
# preview frames on a dark background
for s in [0.3,0.7,1.2,2.0]:
    bgim=Image.new("RGBA",(W,H),(60,50,55,255)); bgim.alpha_composite(frame(s)); bgim.convert("RGB").crop((0,150,W,520)).save(f"/tmp/claude-0/s/399049307632/scratchpad/rw/p{s}.png")
print("ok")
