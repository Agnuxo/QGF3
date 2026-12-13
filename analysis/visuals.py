"""Rebuild all quantitative plates, accessible stills and GIFs from checked summaries."""
from pathlib import Path
import math, json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'figures'
OUT.mkdir(exist_ok=True)
DATA=json.loads((ROOT/'results/summary.json').read_text())
navy,ink,muted,teal,blue,rust,grey,pale,white='#0E2D43','#18374C','#486379','#00766D','#245DA2','#B44C23','#CFDEE3','#F1F6F7','#FFFFFF'
mint='#78E4CB'
credit='Francisco Angulo de Lafuente    /    ORCID 0009-0001-1634-7063'
matplotlib.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'axes.linewidth':0})
fig=plt.figure(figsize=(12.8,5.4),dpi=100)
ax=fig.add_axes((0,0,1,1))
def text(x,y,s,sz=15,c=ink,b=False,a='left',**kw):
    ax.text(x,y,str(s),ha=a,va='center',color=c,fontsize=sz*.72,weight='bold' if b else 'normal',**kw)
def line(x,y,x1,y1,c=grey,l=2,**kw):
    ax.plot([x,x1],[y,y1],color=c,lw=l*.72,solid_capstyle='round',**kw)
def disk(x,y,r,c,edge=None,l=1,**kw):
    ax.add_patch(Circle((x,y),r,facecolor=c,edgecolor=edge or c,lw=l*.72,**kw))
def bar(x,y,w,h,c):
    ax.add_patch(Rectangle((x,y),w,h,facecolor=c))
def ease(t):return .5-.5*math.cos(math.pi*max(0,min(1,t)))
def plate(i,title,unit):
    text(43,38,'QGF3    /    %02d'%i,17,teal,True)
    text(1235,38,unit.upper(),16,muted,True,'right')
    text(42,93,title,33,navy,True)
    line(43,130,1235,130)
    line(43,477,1235,477)
    text(43,507,credit,16,muted)
    text(1235,507,'RESEARCH PREPRINT     /     2026',15,teal,True,'right')
def cover(t):
    text(58,69,'CONDITIONAL RELEASE    /    RESEARCH PREPRINT',20,mint,True)
    text(52,179,'QGF3',116,white,True)
    text(58,285,'When is a contribution created?',33,white,True)
    text(58,342,'Whose identity can it establish?',33,white,True)
    text(58,406,'Software traces   ·   Spatial models   ·   Bell states',22,mint)
    text(58,487,credit,16,'#C5DBE6')
    x0=990;y0=258
    for radius in (115,168,218):
        disk(x0,y0,radius,'none','#365C71',1.5)
    pts=[(x0+178*math.sin(2*math.pi*i/3),y0-178*math.cos(2*math.pi*i/3)) for i in range(3)]
    for i,(x,y) in enumerate(pts):
        on=i!=int(t*3)%3
        line(x,y,x0,y0,mint if on else '#456479',3)
        if on:
            z=(t*3)%1
            disk(x+(x0-x)*z,y+(y0-y)*z,8,white,zorder=3)
        disk(x,y,31,mint if on else navy,mint,2,zorder=4)
        text(x,y,'W'+str(i+1),22,navy if on else mint,True,'center',zorder=5)
    disk(x0,y0,82,navy,mint,2,zorder=4)
    text(x0,y0-13,'2 of 3',30,white,True,'center',zorder=5)
    text(x0,y0+22,'witnesses',17,mint,True,'center',zorder=5)
    text(x0,507,'ELIGIBLE PAIRS   /   SCHEMATIC',15,mint,True,'center')
def order(t):
    plate(1,'Consent moves ahead of the fresh contribution','Event order  /  schematic')
    for j,(tag,y,labels) in enumerate([('QGF2',205,['Prepare','Compute C','Split C','Consent','Rebuild C','Open']),
                                       ('QGF3',354,['Seal','Request','Approve','Two draws','Derive C','Open'])]):
        text(45,y,tag,23,navy,True)
        xs=[217+i*189 for i in range(6)]
        line(xs[0],y,xs[-1],y,grey,5)
        line(xs[0],y,xs[0]+ease(t)*945,y,teal if j else blue,5)
        for k,(x,z) in enumerate(zip(xs,labels)):
            c=rust if z in ('Split C','Compute C') else teal if z in ('Two draws','Derive C') else ink
            disk(x,y,18,c if k<=ease(t)*5+.001 else white,c,2,zorder=3)
            text(x,y,k+1,17,white if k<=ease(t)*5+.001 else c,True,'center',zorder=4)
            text(x,y+47,z,20,c,True,'center')
    text(45,449,'A refusal can prevent delivery even if the earlier design has already computed C.',19,muted)
def controls(t):
    plate(2,'The cutoff changed. Freshness still needs an honest sampler.','Archived checks  /  successes')
    n=DATA['observer']['results']
    for i,(title,k,c) in enumerate([('Original rule at the deadline',6,rust),('Amended rule at the deadline',n['fixed_deadline_openings'],teal),('Altered input · tag verifies',0,teal),('Original input · tag verifies',6,blue),('Preselected by a modified sampler',n['weakened_preselected_openings'],rust)]):
        y=174+54*i
        text(44,y,title,21,ink,True)
        for b in range(6):
            x=605+b*87
            if b<=ease(t)*6:
                disk(x,y,14,c if k else white,c,2)
                if not k:line(x-6,y+6,x+6,y-6,c,2)
            else:disk(x,y,9,grey)
        text(1218,y,f'{k} / 6',22,c,True,'right')
    text(44,447,'Rows 3–4 show authentication success. All other rows show openings. Each row covers six controlled cases.',17,muted)
def timings(t):
    plate(3,'Most of the measured delay occurs in the release phase','QGF3 minus QGF2  /  ms')
    X=lambda v:340+(v+100)*1.08
    for k in range(-100,601,100):
        x=X(k);line(x,163,x,404,muted if not k else grey,1.8 if not k else 1);text(x,430,k,17,muted,False,'center')
    for i,(title,key) in enumerate([('Total elapsed','elapsed_ms'),('Release','release_ms'),('Handshake','handshake_ms')]):
        y=197+88*i
        text(44,y,title,22,navy,True)
        for a,(s,c) in enumerate([('results',teal),('replication',blue)]):
            p=DATA['observer'][s]['timing'][key]
            yy=y+16*(2*a-1);m=p['delta'];lo,hi=p['interval']
            for b,d in enumerate(p['differences']):
                if b<12*ease(t):disk(X(d),yy-5+(b%3)*5,3.8,c,alpha=.32)
            line(X(lo),yy,X(hi),yy,c,4)
            for x in (lo,hi):line(X(x),yy-6,X(x),yy+6,c,2)
            disk(X(m),yy,8,c,white,1.6,zorder=4)
            text(1232,yy,f'{m:+.2f}',20,c,True,'right')
    text(44,454,'Primary',17,teal,True);text(145,454,'Repeat',17,blue,True)
    text(310,454,'Small dots show 12 paired differences per series. Bars show 95% block bootstrap intervals.',17,muted)
def presence(t):
    plate(4,'The inspector’s verdict changes the local result','P1 v2  /  selected scenarios')
    for x,label in [(48,'Substitute'),(380,'Independent verdict'),(789,'Primary'),(1075,'Repeat')]:
        text(x,172,label,20,muted,True)
    for i,(tag,test,v) in enumerate([('Remote','remote copy','Other checks fail'),('Local','local copy','Reject'),('Local','fooled inspector','Incorrectly accept')]):
        y=234+76*i
        bar(43,y-30,1192,60,pale)
        text(51,y,tag,23,navy,True);text(380,y,v,21,ink)
        for k,s in enumerate(('results','replication')):
            count,n=DATA['presence'][s]['trials'][test]
            c=rust if count else teal;x=766+k*265
            for b in range(n):
                if i*3+b<9*ease(t):disk(x+b*34,y,11,c if b<count else white,c,2)
                else:disk(x+b*34,y,7,grey)
            text(x+109,y,f'{count} / {n}',19,c,True)
    text(46,447,'Filled circles indicate openings. Each series covers all three witness pairs with simulated evidence.',18,muted)
def geometry(t):
    plate(5,'Joint feasibility changes the cost of conservative ranging','Admissions  /  20,000 per row')
    dat=DATA['geometry']
    for i,(l,k) in enumerate([('Central  ·  0–1 m','inner'),('Shell  ·  1–3 m','shell'),('Just outside  ·  3–3.1 m','near'),('Farther  ·  3.1–50 m','far'),('Central  ·  one short bound','inner_one_short')]):
        y=207+i*52
        text(44,y,l,19,ink,True)
        n,*res=dat[k]
        for j,(count,c,s) in enumerate(zip(res,[blue,rust,teal],['Initial','Shifted','Joint (v2)'])):
            x=377+j*294
            if not i:text(x,160,s,19,c,True)
            bar(x,y-9,152,18,pale)
            bar(x,y-9,152*count/n*ease(t),18,c)
            text(x+238,y,f'{count:,}',20,c,True,'right')
    text(44,452,'At most one faulty bound here. In a separate two-fault control with delay, 1 of 28 exterior cases passed.',17,muted)
def continuity(t):
    plate(6,'Four turns add delay in all six paired blocks','S1 minus P1  /  seconds')
    for k in range(0,10,2):
        y=407-k*24;line(96,y,1220,y);text(74,y,k,17,muted,False,'right')
    for i,(k,c,title) in enumerate([('elapsed',teal,'End to end'),('release',blue,'Release phase')]):
        n=DATA['continuity'][k]
        text(118+440*i,158,f'{title}   /   median +{n["delta"]/1000:.3f} s',19,c,True)
        for j,z in enumerate(n['differences']):
            x=181+186*j
            if i==0:text(x,438,f'Block {j+1}',18,ink,True,'center')
            x+=-28 if not i else 28
            h=z*.024*ease(t*1.25-j*.05)
            bar(x-23,407-h,46,h,c)
            text(x,391-h,f'{z/1000:.2f}',17,c,True,'center')
def bell(t):
    from fractions import Fraction
    plate(7,'A Bell-state projection cannot identify the holder','Ideal joint probability  /  exact')
    for i,(k,title) in enumerate(zip(['intact','transferred','measured_no_result','independent_replacement'],['Intact pair','New holder','Dephased','Reset A to zero'])):
        x=185+i*303;y=272
        value=Fraction(DATA['bell'][k]);c=teal if i<2 else blue
        disk(x,y,82,'none',pale,19)
        a=[math.pi*2*float(value)*ease(t)*k/128 for k in range(129)]
        ax.plot([x+82*math.sin(b) for b in a],[y-82*math.cos(b) for b in a],color=c,lw=13.7,solid_capstyle='butt')
        text(x,y,str(value),40,c,True,'center')
        text(x,402,title,22,navy,True,'center')
    text(43,448,'All four cases have the same reduced state at B. The ring shows the predicted joint projection probability.',18,muted)
for draw in (cover,order,controls,timings,presence,geometry,continuity,bell):
    frames=[]
    name=draw.__name__
    for step in range(36):
        ax.clear()
        ax.set(xlim=(0,1280),ylim=(540,0))
        ax.axis('off')
        fig.set_facecolor(navy if draw==cover else white)
        draw(step/(36 if draw==cover else 35))
        fig.canvas.draw()
        im=Image.fromarray(__import__('numpy').asarray(fig.canvas.buffer_rgba())).convert('RGB')
        frames.append(im.quantize(192,dither=Image.Dither.NONE))
        if step==35:
            im.save(OUT/(name+'.png'))
            fig.savefig(OUT/(name+'.pdf'),metadata=dict(Author=credit,CreationDate=None,ModDate=None))
    frames[0].save(OUT/(name+'.gif'),save_all=True,append_images=frames[1:],optimize=True,loop=0,
                   duration=[140]*36 if draw==cover else [100]*35+[3300],disposal=1)
    print(name,flush=True)
