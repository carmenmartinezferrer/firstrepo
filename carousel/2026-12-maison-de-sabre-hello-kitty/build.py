# python3 build.py  : writes src/slide-0N.html, then: node ../creative-director-exits/render.js src .
import os
H=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(H,'src')
PINK='#D6447A'
CSS=f'''@font-face{{font-family:Serif;src:url(../../creative-director-exits/fonts/DMSerifDisplay-Regular.ttf)}}
@font-face{{font-family:Sans;src:url(../../creative-director-exits/fonts/Questrial.ttf)}}
*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Sans;color:#fff;background:#000}}
.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.shade{{position:absolute;inset:0}}
.txt{{position:absolute;left:72px;right:72px;bottom:110px}}
h1{{font-family:Serif;font-weight:400;font-size:76px;line-height:1.06;margin-bottom:26px}}
p{{font-size:37px;line-height:1.36}}
b{{color:{PINK};font-weight:400}} h1 b{{color:#F0709F}} .txt p b{{color:#F58BB2}}
.foot{{position:absolute;left:72px;bottom:44px;font-size:19px;letter-spacing:5px;opacity:.9}}
.n{{position:absolute;right:72px;bottom:44px;font-size:19px;letter-spacing:3px;opacity:.9}}
.light{{background:#F7F6F4;color:#222}} .light h1 b,.light p b{{color:{PINK}}}
'''
def photo(img,h1,p,n,stop=62,pos='center'):
    body = f'<p>{p}</p>' if p else ''
    return f'''<img class="bg" src="img/{img}" style="object-position:{pos}">
<div class="shade" style="background:linear-gradient(to top,rgba(0,0,0,.93) 0%,rgba(0,0,0,.86) {stop-22}%,rgba(0,0,0,0) {stop}%)"></div>
<div class="txt"><h1>{h1}</h1>{body}</div><div class="foot">THE DATA FASHION BRIEF</div><div class="n">{n}</div>'''
def split(img,ph,pos,h1,p,n):
    return f'''<img src="img/{img}" style="position:absolute;left:0;top:0;width:1080px;height:{ph}px;object-fit:cover;object-position:center {pos}%">
<div class="txt" style="top:{ph+52}px;bottom:auto"><h1>{h1}</h1><p>{p}</p></div><div class="foot">THE DATA FASHION BRIEF</div><div class="n">{n}</div>'''
slides={}
slides[1]=photo('1.jpg','Why grown women started buying <b>Hello&nbsp;Kitty</b> again','', '',stop=40).replace('<h1>','<h1 style="font-size:84px">')
slides[2]=f'''<div class="txt" style="top:120px;bottom:auto"><div style="width:120px;height:8px;background:{PINK};margin-bottom:44px"></div>
<h1>Adults are buying toys for themselves again, and it even has a name: <b>kidulting.</b></h1></div>
<div style="position:absolute;left:72px;right:72px;top:600px">
<div style="font-size:26px;margin-bottom:18px;color:#222">% of US toy sales, January to June 2026 (Circana)</div>
<div style="display:flex;height:150px;font-family:Serif;font-size:68px">
<div style="width:55%;background:{PINK};color:#fff;display:flex;align-items:center;padding-left:28px">55%</div>
<div style="width:45%;background:#222;color:#fff;display:flex;align-items:center;padding-left:28px">45%</div></div>
<div style="display:flex;font-size:27px;margin-top:16px;color:#222"><div style="width:55%">Households without kids</div><div style="width:45%">Households with kids</div></div>
</div>
<div class="txt" style="bottom:130px"><p>Households without kids bought <b>55% of all US toys</b> in the first half of 2026, more than families with children, and women drove more than half of the growth at the start of the year.</p></div>
<div class="foot">THE DATA FASHION BRIEF</div><div class="n">2 / 5</div>'''
slides[3]=split('7.jpg',760,21,'Luxury brands got the memo.','MAISON de SABRÉ just launched its <b>second Hello Kitty collaboration</b>, Hello Kitty Loves Apples, where she peeks out of a padded leather apple charm (<b>$89</b>) and comes with a matching sunglasses case ($158), both in red, yellow and green.','3 / 5')
slides[4]=split('3.jpg',690,54,'Why it works: childlike is the <b>opposite of AI.</b>','Kids create with no optimisation, no commercial goal and no sense of "good taste", a freedom that feels rare now that algorithms and AI shape what we see. A crafted Hello Kitty charm taps into it, and the brand says the first collab made <b>$1 million in 24 hours</b>.','4 / 5')
slides[5]=split('2.jpg',820,28,'So no, you\'re not too old for <b>Hello Kitty.</b>','I swore I was done with bag charms, and then they put her inside an apple, so here we are! Which one are you taking, red, yellow or green?','5 / 5')
for n,b in slides.items():
    cls=' class="light"' if n==2 else ''
    open(os.path.join(S,f'slide-0{n}.html'),'w').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body{cls}>{b}</body>')
