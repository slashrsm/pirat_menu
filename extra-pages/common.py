# Dessert page (piratpiran.si/desserts). Edit list.txt, then: python3 build.py <repo>
import re, sys, html
repo=sys.argv[1]; L='sl it de en fr es nl hu cs pl zh ko ja sk hr sr ru sq ar pt is'.split()
menu=open(repo+'/site/index.html').read()
css=re.search(r'<style>(.*?)</style>',menu,re.S).group(1)
picker=re.search(r'<span class="pick">.*?</span>',menu,re.S).group(0)
def spans(t): return ''.join(f'<span lang="{l}">{html.escape(x,quote=False)}</span>' for l,x in zip(L,t))
vis=''.join(f'html[data-l={l}] [lang]:not(html):not(option):not(.sl):not([lang={l}]){{display:none}}' for l in L)
js="""(function(){var L=%s,R=document.documentElement,M=document.getElementById('lang'),T=document.getElementById('theme'),mq=matchMedia('(prefers-color-scheme: dark)');
function set(l){R.lang=l;R.dataset.l=l;R.dir=l==='ar'?'rtl':'ltr';M.value=l}
M.onchange=function(){set(M.value);try{localStorage.setItem('pirat-lang',M.value)}catch(e){}};
function pick(){var s;try{s=localStorage.getItem('pirat-lang')}catch(e){}if(L.indexOf(s)>-1)return s;var w=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||''];for(var i=0;i<w.length;i++){var c=w[i].slice(0,2).toLowerCase();if(L.indexOf(c)>-1)return c}return 'en'}
function dark(){return R.dataset.theme?R.dataset.theme==='dark':mq.matches}function paint(){T.textContent=dark()?'☀':'☾';T.setAttribute('aria-label',dark()?'Light mode':'Dark mode')}
T.onclick=function(){var n=dark()?'light':'dark';R.dataset.theme=n;try{localStorage.setItem('pirat-theme',n)}catch(e){}paint()};
if(mq.addEventListener)mq.addEventListener('change',paint);set(pick());paint()})();"""%L
def shell(title,out,extra=''):
    return f'''<!DOCTYPE html>
<html lang="sl" data-l="sl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{title}</title>
<script>try{{var t=localStorage.getItem('pirat-theme');if(t==='dark'||t==='light')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<style>{css}
{vis}
.star{{color:var(--price)}}#theme{{font-size:20px}}header{{padding:28px 16px 10px}}.bar{{padding:8px}}</style></head>
<body>
<header><h1>PIRAT</h1></header>
<div class="bar">{picker}<button type="button" id="theme"></button></div>
<main>{''.join(out)}{extra}</main>
<script>{js}</script>
</body></html>'''

import os
def write(name,page):
    os.makedirs(repo+'/site/'+name,exist_ok=True); open(repo+'/site/'+name+'/index.html','w').write(page); print(name,len(page))
