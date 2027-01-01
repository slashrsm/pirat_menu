# Two-sided A4 handout: page 1 Slovene, page 2 English. Text is read from the built /desserts and /tapas pages.
import re, html, sys
from xml.sax.saxutils import escape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle as S
from reportlab.platypus import Paragraph
d='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-'
for n,f in [('R','SemiBold'),('B','Bold'),('I','SemiBoldItalic')]: pdfmetrics.registerFont(TTFont(n,d+f+'.ttf'))
pdfmetrics.registerFont(TTFont('Sym','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
repo='/home/claude/pirat_menu_clone/site/'
W,H=210*mm,297*mm; black,gold=HexColor('#000000'),HexColor('#5c3d00')
def read(page,lang):
    m=re.search(r'<main>(.*?)</main>',open(repo+page+'/index.html').read(),re.S).group(1)
    out=[]
    for tag,attrs,body in re.findall(r'<(h2|h4|p|article)\b([^>]*)>(.*?)</\1>',m,re.S):
        if tag=='p' and 'note' not in attrs: continue
        src=re.search(r'<h3[^>]*>(.*?)</h3>',body,re.S).group(1) if tag=='article' else body
        t=html.unescape(re.search(rf'<span lang="{lang}">(.*?)</span>',src).group(1))
        pr=re.search(r'<p class="price">(.*?)</p>',body)
        if 'class="star"' in body: t='★ '+t
        out.append((tag,t,pr.group(1) if pr else ''))
    return out
def layout(c,lang,k,draw):
    def para(t,x,y,w,font,size,color=black,align=0,after=0,right=''):
        st=S('s',fontName=font,fontSize=size*k,leading=size*k*1.13,textColor=color,alignment=align)
        rw=15*mm if right else 0
        p=Paragraph(escape(t).replace('★','<font name="Sym" size="%.1f">★</font>'%(size*k*.85)),st); _,h=p.wrap(w-rw,999)
        if draw:
            p.drawOn(c,x,y-h)
            if right: c.setFont('B',size*k); c.setFillColor(black); c.drawRightString(x+w,y-size*k*.93,right)
        return y-h-after*k
    M=13*mm; full=W-2*M; gap=7*mm; col=(full-gap)/2
    y=H-12*mm
    y=para('PIRAT',M,y,full,'B',26,align=1,after=5)
    ds=read('desserts',lang); ts=read('tapas',lang)
    # desserts: two columns
    y=para(ds[0][1],M,y,full,'B',17,gold,1,1)
    y=para(ds[1][1],M,y,full,'I',10,align=1,after=5)
    rest=ds[2:]; cut=next(i for i,x in enumerate(rest) if x[0]=='h2')
    left=rest[:cut]; right=rest[cut:]; ys=[]
    for x0,blocks in ((M,left),(M+col+gap,right)):
        yy=y
        for tag,t,pr in blocks:
            if tag=='h2': yy=para(t,x0,yy-3*k,col,'B',12.5,gold,after=2)
            elif tag=='p': yy=para(t,x0,yy,col,'I',9,after=2)
            else: yy=para(t,x0,yy,col,'R',11,after=2.5,right=pr)
        ys.append(yy)
    y=min(ys)-4*k
    if draw: c.setStrokeColor(gold); c.setLineWidth(1.4); c.line(M,y,W-M,y)
    y-=5*k
    # tapas: four people | six people
    y=para(ts[1][1],M,y,full,'I',10,align=1,after=5)
    groups=[]
    for x in ts[2:]:
        if x[0]=='h2': groups.append([x])
        else: groups[-1].append(x)
    ys=[]
    for x0,g,price in zip((M,M+col+gap),groups,('132,00 €','198,00 €')):
        n4=4 if price.startswith('132') else 6
        yy=para(f"Pirate’s Ultimate Tapas Experience {'za' if lang=='sl' else 'for'} {n4}",x0,y,col,'B',12.5,gold,after=1)
        yy=para(price,x0,yy,col,'B',12,after=1)
        n=0
        for tag,t,_ in g[1:]:
            if tag=='h4': yy=para(t,x0,yy-3*k,col,'B',11,gold,after=1.5)
            elif tag=='article': n+=1; yy=para(f'{n}. {t}',x0,yy,col,'R',10.5,after=1.2)
        ys.append(yy)
    return min(ys)
QR=27*mm; LIMIT=12*mm+QR+3*mm
def qr(c,lang):
    M=13*mm; gap=7*mm; col=(W-2*M-gap)/2
    cap={'sl':('Sladice','Pirate’s Ultimate Tapas','Več jezikov – skenirajte kodo'),'en':('Desserts','Pirate’s Ultimate Tapas','More languages – scan the code')}[lang]
    for x,name,title,url in ((M,'deserti',cap[0],'piratpiran.si/desserts'),(M+col+gap,'tapas',cap[1],'piratpiran.si/tapas')):
        c.drawImage(f'/mnt/user-data/outputs/Pirat_QR_{name}.png',x,11*mm,QR,QR)
        c.setFillColor(black)
        for i,(f,s,t) in enumerate((('B',11,title),('R',10,cap[2]),('R',10,url))): c.setFont(f,s); c.drawString(x+QR+2*mm,11*mm+QR-9*mm-i*5*mm,t)
c=Canvas('/mnt/user-data/outputs/Pirat_sladice_in_tapas_A4.pdf',pagesize=(W,H))
for lang in ('sl','en'):
    k=1.15
    while layout(c,lang,k,False)<LIMIT: k-=.01
    layout(c,lang,k,True); qr(c,lang); print(lang,round(k,2)); c.showPage()
c.save()
