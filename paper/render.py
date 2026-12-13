"""Render the print edition. Run with Python 3 on Windows with Georgia and Calibri."""
from pathlib import Path as P
import os,json,hashlib
w=P(__file__).absolute().parents[1]
os.chdir(w)
read=lambda p:p.read_text('utf-8-sig')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
import io,fitz,glob
from xml.sax.saxutils import escape
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from matplotlib import get_data_path
for n,p in [('text','georgia.ttf'),('bold','georgiab.ttf'),('sans','calibri.ttf'),('head','calibrib.ttf'),('symbol','DejaVuSans.ttf'),('math','DejaVuSerif.ttf')]:
 fm.registerFont(TTFont(n,str((P('C:/Windows/Fonts') if not p.startswith('Deja') else P(get_data_path())/'fonts/ttf')/p)))
def safe(t,font):
 z=[]
 for c in t:
  if ord(c) not in fm.getFont(font).face.charWidths and c!=' ':
   if ord(c) not in fm.getFont('symbol').face.charWidths:print('missing',c)
   z.append('<font name="symbol">'+escape(c)+'</font>')
  else:z.append(escape(c))
 out=''.join(z)
 if font=='math':
  for token in ('P','Q','A'):
   out=out.replace('_'+token,'<sub>'+token+'</sub>')
 return out
W,H=A4;left=56;right=W-left;L=right-left
blue='#153550';teal='#006A65';ink='#182C39';gray='#455F70';line='#C7D9DE'
auth='Francisco Angulo de Lafuente';discl='OpenAI Codex assisted with English drafting, literature retrieval, numerical checks and code for the figures. The underlying research question and experiment records come from the author’s project. This version has not undergone external peer review.'
meta=[];allpages=[]
def paper(source):
 raw=read(source).strip().split('\n');key=source.stem;name,field,title,keywords,ab=raw[:5]
 pages=('\n'.join(raw[5:])).split('@@')
 tmp=io.BytesIO();cv=Canvas(tmp,pagesize=A4,invariant=False);cv.setTitle(title);cv.setAuthor(auth);cv.setSubject(ab);cv.setKeywords(keywords)
 images=[];toc=[];pnum=0
 def rule(y,color=line,width=.65):
  cv.setLineWidth(width);cv.setStrokeColor(HexColor(color));cv.line(left,H-y,right,H-y)
 def label(x,y,t,font='sans',size=9.6,col=gray,align=False):
  cv.setFillColor(HexColor(col));cv.setFont(font,size)
  (cv.drawRightString if align else cv.drawString)(x,H-y,t)
 def page(lines,S,draw):
  y=64.;arr=[];section=None
  def para(t,font='text',sz=10.72,leading=15.1,color=ink,gap=8,indent=0,center=False,offset=0):
   nonlocal y
   ps=ParagraphStyle('simple',fontName=font,fontSize=sz*S,leading=leading*S,textColor=HexColor(color),alignment=1 if center else 0,leftIndent=indent,firstLineIndent=offset)
   p=Paragraph(safe(t,font),ps);_,h=p.wrap(L,H)
   y+=h
   if draw:p.drawOn(cv,left,H-y)
   y+=gap*S
  if pnum==1:
   para(title,'bold',20.8,25.6,blue,10)
   para(auth+'     ·     Independent Researcher, Madrid, Spain','head',11.9,14,ink,2)
   if draw:cv.linkURL('https://orcid.org/0009-0001-1634-7063',(left,H-y-14,left+156,H-y+2),relative=0)
   para('ORCID  0009-0001-1634-7063     /     13 December 2026     /     Version 2.0','sans',10.3,12.5,teal,12)
   if draw:rule(y)
   y+=10
   para('ABSTRACT','head',10.2,12.5,teal,3)
   para(ab,'text',10.25,14.4,ink,8)
   para('Keywords    '+keywords,'sans',9.9,12.1,gray,11)
   if draw:rule(y)
   y+=8
  for s in lines:
   s=s.strip()
   if not s:continue
   if s.startswith('# '):
    if not section:section=s[2:]
    y+=5*S;para(s[2:],'head',15.3,18.3,blue,6)
   elif s.startswith('~ '):para(s[2:],'head',11.7,14,teal,4)
   elif s.startswith('= '):para(s[2:],'math',10.4,14.8,blue,9,center=True)
   elif s.startswith('! '):
    file,caption=s[2:].split('|',1);p=fitz.open(file+'.pdf');h=L*p[0].rect.height/p[0].rect.width;p.close()
    y+=3
    if draw:images.append((pnum-1,file,fitz.Rect(left,y,right,y+h)))
    y+=h+5;para(caption,'sans',9.75,12.1,gray,11)
   elif s.startswith('|'):
    data=[x.split('|') for x in s[1:].split('/ /')];cols=list(zip(*data));assert len(cols)==len(data[0])
    sizes=[max(fm.stringWidth(v,'head' if i==0 else 'sans',10.15*S) for i,v in enumerate(col)) for col in cols];add=(L-sum(sizes))/len(cols)
    if add<4 and draw:print('Tight',key,pnum,add,s[:50])
    y+=3
    for i,rec in enumerate(data):
     x=left;dh=(19 if i==0 else 17)*S
     if draw:
      cv.setFillColor(HexColor('#E4EFF0' if i==0 else '#F4F7F9' if i%2==0 else '#FFFFFF'));cv.rect(left,H-y-dh,L,dh,fill=1,stroke=0)
      for ii,(z,span) in enumerate(zip(rec,sizes)):
       label(x+6 if ii==0 else x+span+add-6,y+dh*.70,z,'head' if not i else 'sans',10.15*S,blue if i==0 else ink,ii!=0)
       x+=span+add
     y+=dh
    if draw:rule(y)
    y+=10*S
   elif s.startswith('% '):para(s[2:],'sans',9.9,12.8,gray,7)
   elif s=='DISC':para(discl,'sans',10,13,gray,8)
   elif s.startswith('@ '):
    bib,link=s[2:].split('|');start=y;para(bib+'  '+link,'sans',9.9,12.6,ink,6,19,False,-19)
    if draw and link:cv.linkURL('https://'+link,(left,H-y+4,right,H-start),relative=0)
   else:para(s)
  if draw:toc.append([1,section or title,pnum])
  return y
 for number,p in enumerate(pages,1):
  pnum=number;lines=p.splitlines()
  small,large=.901,1.078
  for _ in range(10):
   m=(small+large)/2
   if page(lines,m,False)>777:large=m
   else:small=m
  label(left,35,field.upper(),'head',9.45,teal);label(right,35,'RESEARCH PREPRINT    /    DEC 2026','head',9.1,gray,True);rule(44,teal,1.05)
  ht=page(lines,small,True)
  if ht>781:print('OVERFLOW',key,pnum,ht)
  allpages.append((key,pnum,round(ht),round(small,3)))
  rule(790);label(left,810,auth+'    /    '+name,'sans',9.5,gray)
  label(right,810,str(pnum)+'    /    '+str(len(pages)),'head',9.5,teal,True)
  cv.showPage()
 cv.save()
 doc=fitz.open(stream=tmp.getvalue(),filetype='pdf');doc.set_toc(toc)
 for i,file,box in images:
  with fitz.open(file+'.pdf') as pic:doc[i].show_pdf_page(box,pic,0)
 from datetime import datetime
 now=datetime.now().astimezone()
 off=now.strftime('%z')
 stamp=now.strftime('D:%Y%m%d%H%M%S')+off[:3]+"'"+off[3:]+"'"
 doc.set_metadata(dict(title=title,author=auth,subject=ab,keywords=keywords,
     creator='QGF3 research preprint, version 2.0',producer='ReportLab and PyMuPDF',
     creationDate=stamp,modDate=stamp))
 path=w/'paper'/(key+'.pdf');doc.save(path,garbage=4,deflate=True);doc.close()
 meta.append(dict(short=name,field=field,title=title,keywords=keywords,abstract=ab,disclosure=discl,file=str(path),pages=len(pages),sha256=sha(path),md5=hashlib.md5(path.read_bytes()).hexdigest()))
paper(w/'paper/QGF3.paper')
print(allpages)
print(meta[0]['sha256'])
