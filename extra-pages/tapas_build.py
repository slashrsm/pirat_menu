# Tapas tasting page (piratpiran.si/tapas): python3 tapas_build.py <repo>
# Dish names come from the menu page, so they match it. Edit MENUS to change the dishes.
from common import *
MENUS=[(4,132,[[2,0,11,13],[4,5,8,12,'G'],[83,10,'J',6]]),(6,198,[[2,0,1,10,11,13,'C'],[4,15,9,5,8,12,'G'],[83,3,82,'J',6,7]])]
names={}
for i,body in re.findall(r'<article data-i="(\d+)"[^>]*>(.*?)</article>',menu,re.S):
    h3=re.search(r'<h3[^>]*>(.*?)</h3>',body,re.S).group(1)
    got=dict(re.findall(r'<span lang="(\w+)">(.*?)</span>',h3)); names[int(i)]=[html.unescape(got[l]) for l in L]
def row(s):
    p=s.split('|'); assert len(p)==21,(len(p),p[0]); return p
title=['Pirate’s Ultimate Tapas Experience']*21
fixed=row('(Fiksni meni – menjava jedi ni mogoča)|(Menù fisso – non è possibile sostituire i piatti)|(Festes Menü – Gerichte können nicht ausgetauscht werden)|(Set menu – no substitutions)|(Menu fixe – aucun changement de plat possible)|(Menú cerrado – no se pueden cambiar los platos)|(Vast menu – gerechten kunnen niet worden gewisseld)|(Fix menü – az ételek nem cserélhetők)|(Pevné menu – jídla nelze měnit)|(Menu stałe – nie można zamieniać dań)|（固定套餐，菜品不可更换）|(세트 메뉴 – 메뉴 변경 불가)|（セットメニュー・料理の変更はできません）|(Pevné menu – jedlá nie je možné meniť)|(Fiksni meni – zamjena jela nije moguća)|(Фиксни мени – замена јела није могућа)|(Фиксированное меню – замена блюд невозможна)|(Menu fikse – pjatat nuk mund të ndërrohen)|(قائمة ثابتة – لا يمكن تبديل الأطباق)|(Menu fixo – não é possível trocar pratos)|(Fastur matseðill – ekki hægt að skipta út réttum)')
people=row('Za {n} oseb|Per {n} persone|Für {n} Personen|For {n} people|Pour {n} personnes|Para {n} personas|Voor {n} personen|{n} fő részére|Pro {n} osob|Dla {n} osób|{n}人份|{n}인용|{n}名様用|Pre {n} osôb|Za {n} osoba|За {n} особа|На {n} человек|Për {n} persona|لـ {n} أشخاص|Para {n} pessoas|Fyrir {n} manns')
four={'sl':'Za 4 osebe','cs':'Pro 4 osoby','pl':'Dla 4 osób','sk':'Pre 4 osoby','hr':'Za 4 osobe','sr':'За 4 особе','ru':'На 4 человека'}
rounds=[row('Prvi krog|Primo giro|Erste Runde|First round|Premier service|Primera ronda|Eerste ronde|Első kör|První kolo|Pierwsza runda|第一轮|첫 번째 코스|1巡目|Prvé kolo|Prva runda|Прва тура|Первая подача|Raundi i parë|الجولة الأولى|Primeira ronda|Fyrsta umferð'),
 row('Drugi krog|Secondo giro|Zweite Runde|Second round|Deuxième service|Segunda ronda|Tweede ronde|Második kör|Druhé kolo|Druga runda|第二轮|두 번째 코스|2巡目|Druhé kolo|Druga runda|Друга тура|Вторая подача|Raundi i dytë|الجولة الثانية|Segunda ronda|Önnur umferð'),
 row('Tretji krog|Terzo giro|Dritte Runde|Third round|Troisième service|Tercera ronda|Derde ronde|Harmadik kör|Třetí kolo|Trzecia runda|第三轮|세 번째 코스|3巡目|Tretie kolo|Treća runda|Трећа тура|Третья подача|Raundi i tretë|الجولة الثالثة|Terceira ronda|Þriðja umferð')]
J={4:row('Gratinirane jakobove pokrovače s parmezanom, 4 kosi|Capesante gratinate al parmigiano, 4 pezzi|Gratinierte Jakobsmuscheln mit Parmesan, 4 Stück|Gratinated St. James scallops with parmesan, 4 pieces|Coquilles Saint-Jacques gratinées au parmesan, 4 pièces|Vieiras gratinadas con parmesano, 4 unidades|Gegratineerde sint-jakobsschelpen met parmezaan, 4 stuks|Parmezánnal csőben sült Szent Jakab-kagyló, 4 db|Zapékané svatojakubské mušle s parmazánem, 4 ks|Przegrzebki zapiekane z parmezanem, 4 szt.|帕玛森焗扇贝，4只|파르메산을 올린 가리비 그라탱, 4개|帆立のパルメザングラタン 4個|Zapekané jakubské mušle s parmezánom, 4 ks|Gratinirane Jakobove kapice s parmezanom, 4 komada|Гратиниране Јаковљеве капице са пармезаном, 4 комада|Гребешки гратен с пармезаном, 4 шт.|Fistone St. Jacques të gratinuara me parmezan, 4 copë|أسقلوب سان جاك مغطى بالبارميزان في الفرن، 4 قطع|Vieiras gratinadas com parmesão, 4 unidades|Gratíneraðir hörpudiskar með parmesan, 4 stk.')}
J[6]=[x.replace('4 kosi','6 kosov').replace('4 komada','6 komada').replace('4 комада','6 комада').replace('4 copë','6 copë').replace('4','6') for x in J[4]]
names['G']=names[19]
names['C']=names[20]
out=[f'<h2>{spans(title)}</h2><p class="note">{spans(fixed)}</p>']
for n,price,rs in MENUS:
    head=[people[k].format(n=n) if not (n==4 and l in four) else four[l] for k,l in enumerate(L)]
    out.append(f'<section class="deg"><h2>{spans([title[0]+" – "+h for h in head])}</h2><p class="price big">{price},00 €</p>')
    for title_,ids in zip(rounds,rs):
        assert len(ids)==n+('G' in ids)+('C' in ids)
        out.append(f'<h4>{spans(title_)}</h4>')
        for i in ids:
            t=J[n] if i=='J' else names[i]
            out.append(f'<article><h3>{spans(t)}</h3><p class="sl" lang="sl">{html.escape(t[0],quote=False)}</p></article>')
    out.append('</section>')
write('tapas',shell('Pirat Piran – Pirate’s Ultimate Tapas Experience',out,'<style>h4{margin:24px 0 14px;font-size:19px;letter-spacing:.08em;text-transform:uppercase;color:var(--price)}article{margin-bottom:16px}.big{font-size:24px}.deg{margin-top:36px;border-top:1px solid var(--line)}</style>'))
