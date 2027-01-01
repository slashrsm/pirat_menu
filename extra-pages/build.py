# Dessert page (piratpiran.si/desserts). Edit list.txt, then: python3 build.py <repo>
from common import *
out=[]
for line in open('list.txt'):
    line=line.rstrip('\n')
    if not line or line.startswith('#'): continue
    p=line.split('|'); kind,price,t=p[0],p[1],p[2:]
    assert len(t)==21,(len(t),t[0])
    if kind=='H': out.append(f'<h2>{spans(t)}</h2>')
    elif kind=='N': out.append(f'<p class="note">{spans(t)}</p>')
    else:
        star='<span class="star">★ </span>' if kind=='*' else ''
        out.append(f'<article><h3>{star}{spans(t)}</h3><p class="sl" lang="sl">{html.escape(t[0],quote=False)}</p><p class="price">{price} €</p></article>')
write('desserts',shell('Pirat Piran – Sladice · Desserts',out))
