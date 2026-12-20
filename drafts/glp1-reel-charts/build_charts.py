import os, subprocess, shutil, math, random
from PIL import Image, ImageDraw, ImageFont
REPO="/home/user/firstrepo"
OUT=f"{REPO}/drafts/glp1-reel-charts"; os.makedirs(OUT,exist_ok=True)
TMP="/tmp/claude-0/s/399049307632/scratchpad/charts/frames"
SERIF=f"{REPO}/reference-articles/DMSerifDisplay-Regular.ttf"
SANS=f"{REPO}/carousel/creative-director-exits/fonts/Questrial.ttf"
W,H,FPS=1080,1920,30
PINK=(214,68,122); INK=(34,34,34); BG=(247,246,244); BLACK=(17,17,17); GREY=(185,182,178); MUTED=(90,90,90)
F=lambda p,s: ImageFont.truetype(p,s)
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def prog(t,a,d): return ease((t-a)/d)
def ctext(d,x,y,s,f,fill): d.text((x-d.textlength(s,font=f)/2,y),s,font=f,fill=fill)
def wrap(d,s,f,maxw):
    words=s.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def frame_base(title,sub,source,alpha=1):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    y=340
    for ln in wrap(d,title,F(SERIF,82),900): d.text((90,y),ln,font=F(SERIF,82),fill=BLACK); y+=92
    y+=14
    for ln in wrap(d,sub,F(SANS,38),900): d.text((90,y),ln,font=F(SANS,38),fill=INK); y+=48
    for i,ln in enumerate(wrap(d,source,F(SANS,30),900)): d.text((90,1560+i*40),ln,font=F(SANS,30),fill=MUTED)
    return im,d
def render(name,secs,draw):
    if os.path.exists(TMP): shutil.rmtree(TMP)
    os.makedirs(TMP)
    n=int(secs*FPS)
    for i in range(n):
        im=draw(i/FPS); im.save(f"{TMP}/{i:04d}.png")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-r",str(FPS),"-i",f"{TMP}/%04d.png","-c:v","libx264","-pix_fmt","yuv420p","-crf","18",f"{OUT}/{name}.mp4"],check=True)
    draw(secs).save(f"{OUT}/{name}-still.png")

# 1 sizes, diverging horizontal bars, labels on the opposite side of the axis
def c1(t):
    im,d=frame_base("Plus sizes fell while the smaller sizes grew","% change in US clothing sales, 12 months to October 2026, against the year before","Source: Circana, via MarketWatch, 7 Dec 2026. Regular (missy) sizes are below a US 18. EU and letter sizes are approximate and vary by brand")
    cx=540; s=62; bh=120
    d.line([cx,720,cx,1460],fill=GREY,width=3)
    rows=[(["Plus sizes","US 18 and up","EU 50+, XXL+"],-6,PINK,0.5,860),(["Regular sizes","below US 18","EU 34 to 48, XS to XL"],3,BLACK,2.4,1180)]
    for lab,v,col,start,y in rows:
        p=prog(t,start,1.5); L=abs(v)*s*p
        f1,f2=F(SANS,44),F(SANS,34)
        ty=y+bh/2-70
        if v<0:
            d.text((cx+28,ty),lab[0],font=f1,fill=INK); d.text((cx+28,ty+54),lab[1],font=f2,fill=MUTED); d.text((cx+28,ty+96),lab[2],font=f2,fill=MUTED)
            d.rectangle([cx-L,y,cx,y+bh],fill=col)
        else:
            d.text((cx-28-d.textlength(lab[0],font=f1),ty),lab[0],font=f1,fill=INK)
            d.text((cx-28-d.textlength(lab[1],font=f2),ty+54),lab[1],font=f2,fill=MUTED)
            d.text((cx-28-d.textlength(lab[2],font=f2),ty+96),lab[2],font=f2,fill=MUTED)
            d.rectangle([cx,y,cx+L,y+bh],fill=col)
        if p>0.02:
            val=round(abs(v)*p); txt=("-" if v<0 else "+")+f"{val}%"
            f=F(SANS,64); tw=d.textlength(txt,font=f)
            if v<0:
                if L>tw+48: d.text((cx-L+24,y+24),txt,font=f,fill=(255,255,255))
            else: d.text((cx+L+24,y+24),txt,font=f,fill=INK)
    return im
render("01-sizes-circana",7,c1)

# 2a/2b Gallup
def gallup(show2):
    def dr(t):
        im,d=frame_base("Adults taking a GLP-1 drug to lose weight","% of US adults, Gallup survey","Source: Gallup, 2026")
        base=1380; s=62
        d.line([120,base,960,base],fill=GREY,width=3)
        bars=[("2024",3,BLACK,0.4 if not show2 else -5),("2026",11,PINK,0.4)] if show2 else [("2024",3,BLACK,0.4)]
        for i,(lab,v,col,start) in enumerate(bars):
            x=330 if i==0 else 750
            p=prog(t,start,1.5); h=v*s*p
            d.rectangle([x-130,base-h,x+130,base],fill=col)
            ctext(d,x,base+20,lab,F(SANS,44),INK)
            if p>0.02: ctext(d,x,base-h-90,f"{round(v*p)}%",F(SANS,72),INK)
        return im
    return dr
render("02a-gallup-2024",5,gallup(False))
render("02b-gallup-2026",6,gallup(True))

# 3 quote card
def c3(t):
    im=Image.new("RGB",(W,H),BLACK); d=ImageDraw.Draw(im)
    a=prog(t,0,0.5)
    col=lambda c: tuple(int(17+(x-17)*a) for x in c)
    y=760
    for ln in ["\u201cA real","turning point\u201d"]:
        d.text((90,y),ln,font=F(SERIF,120),fill=col((255,255,255))); y+=140
    d.text((90,y+40),"Kristen Classi-Zummo, apparel adviser, Circana",font=F(SANS,38),fill=col((200,200,200)))
    d.text((90,1560),"Source: MarketWatch, 7 Dec 2026",font=F(SANS,30),fill=col((150,150,150)))
    return im
render("03-quote-turning-point",4,c3)

# 4 DXL
def c4(t):
    im,d=frame_base("Destination XL sales fell by $85 million","Net sales, $ millions, by financial year (2025 ended January 2026)","Source: Destination XL annual report. The company says GLP-1 drugs likely weighed on demand")
    base=1400; s=0.7
    d.line([120,base,960,base],fill=GREY,width=3)
    for i,(lab,v,col,start) in enumerate([("2024",805,BLACK,0.4),("2025",720,PINK,1.6)]):
        x=330 if i==0 else 750
        p=prog(t,start,1.3); h=v*s*p
        d.rectangle([x-130,base-h,x+130,base],fill=col)
        ctext(d,x,base+20,lab,F(SANS,44),INK)
        if p>0.02: ctext(d,x,base-h-84,f"${round(v*p)}M",F(SANS,64),INK)
    a=prog(t,3.2,0.6)
    if a>0:
        c=tuple(int(BG[k]+(PINK[k]-BG[k])*a) for k in range(3))
        ctext(d,750,690,"down 11%",F(SERIF,70),c)
    return im
render("04-destination-xl",7,c4)

# 5 size volatility: before one size, now a moving range (illustration)
SIZES=["XS","S","M","L","XL","XXL","XXXL","XXXXL"]
LIGHT=tuple(int(BG[k]+(PINK[k]-BG[k])*0.35) for k in range(3))
def tags(d,y,lit,alpha=1):
    for i,s in enumerate(SIZES):
        x=90+i*113
        fill,out,tc=BG,INK,INK
        if lit.get(i)=="main": fill,out,tc=PINK,PINK,(255,255,255)
        elif lit.get(i)=="spread": fill,out,tc=LIGHT,PINK,INK
        d.rounded_rectangle([x,y,x+104,y+100],radius=18,fill=fill,outline=out,width=3)
        fs=36
        while d.textlength(s,font=F(SANS,fs))>88: fs-=2
        f=F(SANS,fs); d.text((x+52-d.textlength(s,font=f)/2,y+50-fs*0.55),s,font=f,fill=tc)
def person(d,cx,cy,col=BLACK):
    d.ellipse([cx-36,cy-110,cx+36,cy-38],fill=col)
    d.rounded_rectangle([cx-62,cy-24,cx+62,cy+110],radius=50,fill=col)
def arrow(d,x1,y1,x2,y2,p,col=PINK,w=7):
    if p<=0: return
    xe,ye=x1+(x2-x1)*p,y1+(y2-y1)*p
    d.line([x1,y1,xe,ye],fill=col,width=w)
    ang=math.atan2(ye-y1,xe-x1); L=26; s=15
    bx,by=xe-L*math.cos(ang),ye-L*math.sin(ang)
    d.polygon([(xe,ye),(bx+s*math.sin(ang),by-s*math.cos(ang)),(bx-s*math.sin(ang),by+s*math.cos(ang))],fill=col)
def tag(d,cx,cy,label,a,filled):
    if a<=0: return
    w,h=220,96
    fill=PINK if filled else LIGHT
    fill=tuple(int(BG[k]+(fill[k]-BG[k])*a) for k in range(3)); out=tuple(int(BG[k]+(PINK[k]-BG[k])*a) for k in range(3))
    tc=tuple(int(BG[k]+((255 if filled else 34)-BG[k])*a) for k in range(3))
    d.rounded_rectangle([cx-w//2,cy-h//2,cx+w//2,cy+h//2],radius=20,fill=fill,outline=out,width=4)
    f=F(SANS,44); d.text((cx-d.textlength(label,font=f)/2,cy-26),label,font=f,fill=tc)
def c5(t):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    y=340
    for ln in wrap(d,"Planning sizes just got harder",F(SERIF,82),900): d.text((90,y),ln,font=F(SERIF,82),fill=BLACK); y+=92
    # before: one person, one arrow, one size
    d.text((90,610),"Before",font=F(SERIF,56),fill=BLACK)
    person(d,230,800)
    arrow(d,320,800,600,800,prog(t,0.3,0.5))
    tag(d,720,800,"XXXL",prog(t,0.7,0.3),True)
    # now: same person, arrows to several sizes, biggest to smallest
    if t>1.3:
        d.text((90,990),"Now",font=F(SERIF,56),fill=BLACK)
        person(d,230,1290)
        sizes=["XXXL","XXL","XL","L"]; ys=[1120,1235,1350,1465]
        for i,(lab,yc) in enumerate(zip(sizes,ys)):
            st=1.6+i*0.6
            arrow(d,320,1290,600,yc,prog(t,st,0.4))
            last=(i==3 and t>st+0.4) or (i<3 and st+0.4<t<st+1.0)
            tag(d,720,yc,lab,prog(t,st+0.35,0.25),last)
    d.text((90,1620),"Illustration, not data",font=F(SANS,30),fill=MUTED)
    return im
render("05-size-volatility",7,c5)

# 6 runway waffle
def c6(t):
    im,d=frame_base("Who walked the spring 2026 runways","% of looks by model size, New York, London, Milan and Paris","Source: Vogue Business size inclusivity report, spring/summer 2026 (9,038 looks)")
    sq,gap=54,10; x0=540-(10*sq+9*gap)//2; y0=640
    n=int(round(100*prog(t,0.4,2.4)))
    for k in range(100):
        r,c=k//10,k%10; x=x0+c*(sq+gap); y=y0+r*(sq+gap)
        if k<n: col=BLACK if k<97 else (GREY if k<99 else PINK)
        else: col=(230,228,225)
        d.rectangle([x,y,x+sq,y+sq],fill=col)
    a=prog(t,2.9,0.5)
    if a>0:
        ly=y0+10*(sq+gap)+24
        items=[(BLACK,"Very small (US 0 to 4)","97%"),(GREY,"Regular size","2%"),(PINK,"Plus-size","1%")]
        for i,(col,lab,v) in enumerate(items):
            y=ly+i*62
            c=tuple(int(BG[k]+(col[k]-BG[k])*a) for k in range(3)); tc=tuple(int(BG[k]+(INK[k]-BG[k])*a) for k in range(3))
            d.rectangle([x0,y+6,x0+40,y+46],fill=c)
            d.text((x0+60,y),lab,font=F(SANS,40),fill=tc)
            d.text((x0+10*(sq+gap)-gap-d.textlength(v,font=F(SANS,40)),y),v,font=F(SANS,40),fill=tc)
    return im
render("06-runway-vogue-business",7,c6)
print("done")

# 2c camera move: start on the finished Gallup chart, slide to the 11% bar, arrow into Circana's 43%
def bar_only():
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    base=1380; s=62; x=750; h=11*s
    d.rectangle([x-130,base-h,x+130,base],fill=PINK)
    ctext(d,x,base-h-90,"11%",F(SANS,72),INK)
    ctext(d,x,base+20,"of US adults",F(SANS,40),INK)
    return im
FULL=None; BAR=None
def c2c(t):
    global FULL,BAR
    if FULL is None: FULL=gallup(True)(10); BAR=bar_only()
    X0=560; VW=X0+W
    fade=prog(t,0.6,0.8)
    left=Image.blend(FULL,BAR,fade)
    V=Image.new("RGB",(VW,H),BG); V.paste(left,(0,0)); d=ImageDraw.Draw(V)
    ta=prog(t,1.3,0.6)
    if ta>0:
        c=lambda col: tuple(int(BG[k]+(col[k]-BG[k])*ta) for k in range(3))
        y=340
        for ln in wrap(d,"And in homes where someone takes one",F(SERIF,76),900):
            d.text((X0+90,y),ln,font=F(SERIF,76),fill=c(BLACK)); y+=86
        d.text((X0+90,y+14),"% of households with a current GLP-1 user",font=F(SANS,38),fill=c(INK))
        d.text((X0+90,1560),"Source: Circana survey of households with a current GLP-1 user",font=F(SANS,30),fill=c(MUTED))
    cx,cy,r,w=X0+700,1060,210,58
    ap=prog(t,1.6,0.8)
    if ap>0:
        x1,x2=900,cx-r-50; ay=1060
        xe=x1+(x2-x1)*ap
        d.line([x1,ay,xe,ay],fill=PINK,width=8)
        d.polygon([(xe+26,ay),(xe-6,ay-20),(xe-6,ay+20)],fill=PINK)
    ra=prog(t,2.0,0.4)
    if ra>0:
        rc=tuple(int(BG[k]+(230-BG[k]+[0,-2,-5][k])*ra) for k in range(3))
        d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=rc,width=w)
    rp=prog(t,2.4,1.4)
    if rp>0:
        d.arc([cx-r,cy-r,cx+r,cy+r],start=-90,end=-90+360*0.43*rp,fill=PINK,width=w)
        ctext(d,cx,cy-74,f"{round(43*rp)}%",F(SERIF,128),BLACK)
    a=prog(t,3.2,0.6)
    if a>0:
        col=tuple(int(BG[k]+(INK[k]-BG[k])*a) for k in range(3))
        ctext(d,cx,cy+r+50,"bought clothes or shoes",F(SANS,44),col)
        ctext(d,cx,cy+r+104,"because of it, in the last 3 months",F(SANS,44),col)
    camx=X0*prog(t,0.6,1.4)
    return V.crop((int(camx),0,int(camx)+W,H))
render("02c-circana-43-of-glp1-homes",7,c2c)

# 7 Vogue Business SS27: donut of looks by model size (Carmen's screenshot of Vogue Business's chart)
def c7(t):
    im,d=frame_base("Plus-size models walked under 1% of SS27 looks","% of womenswear runway looks by model size, spring/summer 2027 shows","Source: Vogue Business analysis of Vogue Runway data. Mid-size is US 6 to 12 (UK 10 to 16), plus-size is US 14+ (UK 18+)")
    cx,cy,R,r=540,1030,280,170
    segs=[(95.9,BLACK),(3.6,GREY),(0.5,PINK)]
    total=100*prog(t,0.4,2.2)
    acc=0
    d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(230,228,225))
    for v,col in segs:
        a0=acc; a1=min(acc+v,total)
        if a1>a0: d.pieslice([cx-R,cy-R,cx+R,cy+R],start=-90+3.6*a0,end=-90+3.6*a1,fill=col)
        acc+=v
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=BG)
    if total>1:
        ctext(d,cx,cy-84,f"{round(min(total,95.9))}%",F(SERIF,110),BLACK)
        ctext(d,cx,cy+44,"straight-size",F(SANS,38),INK)
    a=prog(t,2.8,0.6)
    if a>0:
        c=lambda col: tuple(int(BG[k]+(col[k]-BG[k])*a) for k in range(3))
        # callout to the plus-size sliver near 12 o'clock
        ang=math.radians(-90+3.6*99.75); px,py=cx+R*math.cos(ang),cy+R*math.sin(ang)
        d.line([px,py-4,px+110,py-44],fill=c(PINK),width=5)
        d.text((px+122,py-70),"Plus-size, under 1%",font=F(SANS,40),fill=c(PINK))
        ly=1360
        for i,(col,lab,v) in enumerate([(BLACK,"Straight-size (US 0 to 4)","96%"),(GREY,"Mid-size (US 6 to 12)","4%"),(PINK,"Plus-size (US 14+)","under 1%")]):
            y=ly+i*56
            d.rectangle([180,y+6,216,y+42],fill=c(col))
            d.text((236,y),lab,font=F(SANS,38),fill=c(INK))
            d.text((900-d.textlength(v,font=F(SANS,38)),y),v,font=F(SANS,38),fill=c(INK))
    return im
render("07-runway-vogue-business-ss27",7,c7)

# 8 Vogue Business line chart since FW23: London and New York (all points labelled in Vogue Business's chart)
SEAS=["FW23","SS24","FW24","SS25","FW25","SS26","FW26","SS27"]
LDN=[7.3,11.2,12.1,13.1,7.2,9.5,7.3,4.1]
NYC=[6.3,6.4,3.9,6.3,3.3,2.5,2.3,3.5]
def r_half(v): return int(math.floor(v+0.5))
def c8(t):
    im,d=frame_base("London went from 13% to 4% in two years","% of womenswear looks on mid-size or plus-size models, by fashion week","Source: Vogue Business analysis of Vogue Runway data. Mid-size is US 6 to 12, plus-size is US 14+")
    x0,x1,yb,yt=170,980,1400,720
    X=lambda i: x0+(x1-x0)*i/7
    Y=lambda v: yb-(yb-yt)*v/15
    for g in [0,5,10,15]:
        y=Y(g)
        for xx in range(x0,x1,24): d.line([xx,y,xx+12,y],fill=(215,212,208),width=2)
        d.text((x0-20-d.textlength(f"{g}%",font=F(SANS,30)),y-18),f"{g}%",font=F(SANS,30),fill=MUTED)
    for i,s in enumerate(SEAS):
        ctext(d,X(i),yb+22,s,F(SANS,28),INK)
    p=7*prog(t,0.4,3.6)
    for vals,col,w in [(NYC,BLACK,6),(LDN,PINK,8)]:
        pts=[]
        for i in range(8):
            if i<=p: pts.append((X(i),Y(vals[i])))
        k=int(p)
        if k<7 and p>k:
            f=p-k; pts.append((X(k)+(X(k+1)-X(k))*f, Y(vals[k]+(vals[k+1]-vals[k])*f)))
        if len(pts)>1: d.line(pts,fill=col,width=w,joint="curve")
        for i in range(min(k+1,8)):
            cx,cy=X(i),Y(vals[i]); d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=col)
    # labels at start, London peak, and the end
    def lab(i,vals,col,dy,dx=0):
        if p>=i: ctext(d,X(i)+dx,Y(vals[i])+dy,f"{r_half(vals[i])}%",F(SANS,36),col)
    lab(0,LDN,PINK,-56,20); lab(3,LDN,PINK,-56); lab(7,LDN,PINK,-56)
    lab(0,NYC,BLACK,16,34); lab(7,NYC,BLACK,16)
    a=prog(t,4.2,0.5)
    if a>0:
        c=lambda col: tuple(int(BG[k]+(col[k]-BG[k])*a) for k in range(3))
        ly=yb+90
        d.line([x0,ly+22,x0+50,ly+22],fill=c(PINK),width=8); d.text((x0+64,ly),"London",font=F(SANS,38),fill=c(INK))
        d.line([x0+300,ly+22,x0+350,ly+22],fill=c(BLACK),width=6); d.text((x0+364,ly),"New York",font=F(SANS,38),fill=c(INK))
    return im
render("08-runway-london-new-york-since-fw23",8,c8)

# 7b Vogue Business SS26 donut, to match the voiceover (97%): donut of looks by model size (Carmen's screenshot of Vogue Business's chart)
def c7b(t):
    im,d=frame_base("97% of runway looks were straight-size","% of womenswear runway looks by model size, spring/summer 2026 shows","Source: Vogue Business size inclusivity report, SS26 (9,038 looks). Mid-size is US 6 to 12 (UK 10 to 16), plus-size is US 14+ (UK 18+)")
    cx,cy,R,r=540,1030,280,170
    segs=[(97.1,BLACK),(2.0,GREY),(0.9,PINK)]
    total=100*prog(t,0.4,2.2)
    acc=0
    d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(230,228,225))
    for v,col in segs:
        a0=acc; a1=min(acc+v,total)
        if a1>a0: d.pieslice([cx-R,cy-R,cx+R,cy+R],start=-90+3.6*a0,end=-90+3.6*a1,fill=col)
        acc+=v
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=BG)
    if total>1:
        ctext(d,cx,cy-84,f"{round(min(total,97.1))}%",F(SERIF,110),BLACK)
        ctext(d,cx,cy+44,"straight-size",F(SANS,38),INK)
    a=prog(t,2.8,0.6)
    if a>0:
        c=lambda col: tuple(int(BG[k]+(col[k]-BG[k])*a) for k in range(3))
        # callout to the plus-size sliver near 12 o'clock
        ang=math.radians(-90+3.6*99.55); px,py=cx+R*math.cos(ang),cy+R*math.sin(ang)
        d.line([px,py-4,px+110,py-44],fill=c(PINK),width=5)
        d.text((px+122,py-70),"Plus-size, about 1%",font=F(SANS,40),fill=c(PINK))
        ly=1360
        for i,(col,lab,v) in enumerate([(BLACK,"Straight-size (US 0 to 4)","97%"),(GREY,"Mid-size (US 6 to 12)","2%"),(PINK,"Plus-size (US 14+)","about 1%")]):
            y=ly+i*56
            d.rectangle([180,y+6,216,y+42],fill=c(col))
            d.text((236,y),lab,font=F(SANS,38),fill=c(INK))
            d.text((900-d.textlength(v,font=F(SANS,38)),y),v,font=F(SANS,38),fill=c(INK))
    return im
render("07b-runway-vogue-business-ss26-97",7,c7b)
