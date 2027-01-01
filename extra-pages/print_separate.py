# Two separate two-sided A4 sheets (page 1 Slovene, page 2 English): desserts, and the tapas set menu.
head=open(__file__.replace('print_separate','print_offers')).read().split('def layout(')[0]
exec(head)
OUT='/mnt/user-data/outputs/'
M=18*mm; QR=28*mm; LIMIT=16*mm+QR+4*mm
def para(c,k,draw,t,x,y,w,font,size,color=black,align=1,after=0,right=''):
    st=S('s',fontName=font,fontSize=size*k,leading=size*k*1.15,textColor=color,alignment=align)
    rw=22*mm if right else 0
    p=Paragraph(escape(t).replace('★','<font name="Sym" size="%.1f">★</font>'%(size*k*.85)),st); _,h=p.wrap(w-rw,999)
    if draw:
        p.drawOn(c,x,y-h)
        if right: c.setFont('B',size*k); c.setFillColor(black); c.drawRightString(x+w,y-size*k*.93,right)
    return y-h-after*k
def desserts(c,lang,k,draw):
    b=read('desserts',lang); full=W-2*M
    y=para(c,k,draw,'PIRAT',M,H-16*mm,full,'B',24,after=4)
    y=para(c,k,draw,b[0][1],M,y,full,'B',17,gold,after=1)
    y=para(c,k,draw,b[1][1],M,y,full,'I',11,after=5)
    for tag,t,pr in b[2:]:
        if tag=='h2': y=para(c,k,draw,t,M,y-6*k,full,'B',14.5,gold,0,3)
        elif tag=='p': y=para(c,k,draw,t,M,y,full,'I',10,black,0,2)
        else: y=para(c,k,draw,t,M,y,full,'R',13,black,0,3.5,pr)
    return y
def tapas(c,lang,k,draw):
    b=read('tapas',lang); full=W-2*M; gap=9*mm; col=(full-gap)/2
    y=para(c,k,draw,'PIRAT',M,H-16*mm,full,'B',24,after=5)
    y=para(c,k,draw,b[1][1],M,y,full,'I',12,after=10)
    groups=[]
    for x in b[2:]:
        if x[0]=='h2': groups.append([x])
        else: groups[-1].append(x)
    ys=[]
    for x0,g,n,price in zip((M,M+col+gap),groups,(4,6),('132,00 €','198,00 €')):
        yy=para(c,k,draw,'Pirate’s Ultimate Tapas Experience',x0,y,col,'B',14,gold,after=1)
        yy=para(c,k,draw,f"{'za' if lang=='sl' else 'for'} {n}",x0,yy,col,'B',20,after=1)
        yy=para(c,k,draw,price,x0,yy,col,'B',14,after=3)
        i=0
        for tag,t,_ in g[1:]:
            if tag=='h4': yy=para(c,k,draw,t,x0,yy-5*k,col,'B',12.5,gold,after=2.5)
            else: i+=1; yy=para(c,k,draw,f'{i}. {t}',x0,yy,col,'R',11.5,black,0,2)
        ys.append(yy)
    return min(ys)
def frame(c):
    c.setStrokeColor(gold); c.setLineWidth(2.2); c.rect(10*mm,10*mm,W-20*mm,H-20*mm); c.setLineWidth(.9); c.rect(11.5*mm,11.5*mm,W-23*mm,H-23*mm)
def qr(c,lang,name):
    more,scan={'sl':('Več jezikov','Skenirajte kodo'),'en':('More languages','Scan the code')}[lang]
    x=W/2-36*mm
    c.drawImage(OUT+f'Pirat_QR_{name}.png',x,16*mm,QR,QR); c.setFillColor(black)
    for i,(f,s,t) in enumerate((('B',12,more),('R',11,scan),('R',11,f"piratpiran.si/{'desserts' if name=='deserti' else 'tapas'}"))):
        c.setFont(f,s); c.drawString(x+QR+3*mm,16*mm+QR-9*mm-i*6*mm,t)
for fn,layout,name in (('Pirat_sladice_A4',desserts,'deserti'),('Pirat_tapas_meni_A4',tapas,'tapas')):
    c=Canvas(OUT+fn+'.pdf',pagesize=(W,H))
    for lang in ('sl','en'):
        k=1.5
        while layout(c,lang,k,False)<LIMIT: k-=.01
        end=layout(c,lang,k,False)
        layout(c,lang,k,True); frame(c); qr(c,lang,name); print(fn,lang,round(k,2),round((end-LIMIT)/mm)); c.showPage()
    c.save()
