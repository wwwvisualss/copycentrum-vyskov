"""Sestaví index.html a cenik.html. Spuštění: python3 build.py
Rozvržení podle koox.co.uk (ukázka 14 v ukazky/koox.html)."""
import re
from cenik_data import CENIK

# Služby: štítek, název, cena, fotka, položka ve formuláři, fotka přes celou dlaždici
services=[
('Na počkání','Kopírování A4 a A3','od <b>2 Kč</b>','kopirovani','Kopírování černobíle',0),
('Až do A0','Velkoformátový tisk','od <b>60 Kč</b>','tisk','Velkoformátový tisk',0),
('Z vašich souborů','Vizitky a letáky','od <b>1,50 Kč</b>','tiskoviny','Vizitky, letáky, pozvánky',0),
('Od A7 do A3','Laminování','od <b>3,50 Kč</b>','lamino','Laminování',1),
('Černé, modré, bordó','Diplomové práce','desky <b>200 Kč</b>','diplomky','Vazby, diplomové práce',0),
('Kroužková i drátěná','Vazby','od <b>25 Kč</b>','vazba','Vazby, diplomové práce',0),
('Do 24 hodin','Expresní razítka','na dotaz','razitka','Razítka',0),
('31 druhů dárků','Fotodárky','na dotaz','hrnek_magic','Fotodárky',0),
]
kal=('Z vašich fotek','Kalendáře','od <b>150 Kč</b>','kalendare','Kalendáře',0)  # je mezi fotodárky
more=[
('Barevné kopírování','A4 od 10 Kč','Kopírování barevně','kopirovani.html'),
('Skenování do A0','A4 od 4 Kč','Skenování','velkoformat.html'),
('Termovazba','A4 80 Kč','Vazby, diplomové práce','vazby.html'),
('Potisk knižních desek','řádek 100 Kč','Knižní desky','diplomove-prace.html'),
('Grafické práce','podle zadání','Grafické práce','tiskoviny.html'),
('Faxy a e-maily','i do zahraničí','Něco jiného','#kalkulace'),
]
# Podstránky služeb – texty z původního webu copyvyskov.cz
# img: (název fotky, výřez?), ceny: názvy tabulek z cenik_data.py
pages={
'kopirovani':dict(img='kopirovani',name='Kopírování a tisk',h1='Kopírování a tisk <em>na počkání</em>',srv='Kopírování černobíle',
  intro='Kopírujeme a tiskneme černobíle i barevně ve špičkové digitální kvalitě. Běžné zakázky uděláme na počkání, velké do druhého dne nebo podle domluvy.',
  pts=['Zmenšení i zvětšení od 25 do 400 %','Oboustranné kopírování','Velký výběr barevných papírů a kartonů','Levný jednobarevný tisk letáků v sedmi barvách','Fotografie A4 za 30 Kč, A3 za 60 Kč'],
  ceny=['Černobílé kopírování','Barevné kopírování']),
'velkoformat':dict(img='tisk',name='Velkoformátový tisk',h1='Velkoformátový tisk <em>až do A0</em>',srv='Velkoformátový tisk',
  intro='Tiskneme, kopírujeme i skenujeme až do formátu A0, černobíle i barevně. Běžné zakázky na počkání, velké do druhého dne.',
  pts=['Výkresy, plány a schémata','Katastrální mapy, územní plány a inženýrské sítě','Plakáty, postery a prezentační materiály','Fotografie, obrazy a mapy','Přílohy seminárních a diplomových prací','Skenování do A0 za cenu kopie'],
  ceny=['Velkoformát černobíle','Velkoformát barevně','Skenování']),
'tiskoviny':dict(img='tiskoviny',name='Grafické práce a tiskoviny',h1='Vizitky, letáky <em>a pozvánky</em>',srv='Vizitky, letáky, pozvánky',
  intro='Navrhneme a vytiskneme vizitky, pozvánky, letáky a další tiskoviny. Přineste vlastní soubor, nebo vám návrh připravíme.',
  pts=['Vizitky a pozvánky','Dárkové poukazy a blahopřání','Svatební oznámení a novoročenky','Letáky plnobarevně i levně jednou barvou'],
  ceny=['Vizitky']),
'laminovani':dict(img='lamino',full=1,name='Laminování',h1='Laminování <em>od A7 do A3</em>',srv='Laminování',
  intro='Zatavíme papír do průhledné fólie, která ho chrání před vlhkem a ušpiněním. Malé množství na počkání, větší podle dohody.',
  pts=['Od malých kartiček po formát A3','Lesklá i matná fólie'],
  ceny=['Laminování']),
'diplomove-prace':dict(img='diplomky',name='Diplomové práce',h1='Diplomku vytiskneme <em>i svážeme</em>',srv='Vazby, diplomové práce',
  intro='Vytiskneme a svážeme diplomové, bakalářské i seminární práce včetně potisku desek. Pošlete nám soubor a termín, cenu potvrdíme e-mailem.',
  pts=['Desky černé, modré nebo bordó','Potisk desek zlatý, stříbrný nebo barevný','Potisk 100 Kč za řádek','Přílohy a výkresy vytiskneme až do A0'],
  ceny=['Knižní desky a další vazby']),
'vazby':dict(img='vazba',name='Vazby',h1='Vazby a <em>knihařské práce</em>',srv='Vazby, diplomové práce',
  intro='Nabízíme kompletní knihařské zpracování: kroužkové vazby plastové i kovové, vazby šité drátem, brožury, řezání, děrování a skládání.',
  pts=['Kroužková vazba pro 2 až 450 listů','Drátěná vazba pro 2 až 140 listů, hřbet černý, bílý nebo stříbrný','Drátěná vazba neumožňuje vkládat ani vyměňovat listy','Termovazba a nasunovací vazba','Brožury, řezání, děrování a skládání'],
  ceny=['Kroužková vazba A4','Knižní desky a další vazby']),
'razitka':dict(img='razitka',name='Expresní razítka',h1='Razítka Modico <em>do 24 hodin</em>',srv='Razítka',
  intro='Blesková razítka Modico vyrábíme nejnovější technologií. Jsou přesná a čistá a tisk i tělo razítka mohou být barevné. Razítko vyrobíme do 24 hodin.',
  pts=['Otisknou i drobné písmo a jemné linky','Na razítku může být i fotografie','Barvu otisku vyberete podle inkoustu','Nemají otáčecí mechanismus, takže se nezadrhávají','Vydrží víc otisků než běžná razítka','I kapesní provedení na cesty'],
  ceny=[]),
'kalendare':dict(img='kalendare',name='Kalendáře',h1='Kalendáře <em>z vašich fotek</em>',srv='Kalendáře',
  intro='Z vašich fotografií vyrobíme nástěnné, stolní i kapesní kalendáře. Svážeme je drátěnou vazbou.',
  pts=['Nástěnné kalendáře A5, A4 a A3','Stolní kalendáře měsíční i čtrnáctidenní','Kapesní kalendáříky do peněženky'],
  ceny=['Stolní kalendáře','Závěsné kalendáře']),
}
page_of={p['img']:k for k,p in pages.items()}|{'hrnek_magic':'fotodarky'}
btn={'kopirovani':'Poptat kopírování','velkoformat':'Poptat tisk','tiskoviny':'Poptat tiskoviny','laminovani':'Poptat laminování','diplomove-prace':'Poptat vazbu diplomky','vazby':'Poptat vazbu','razitka':'Poptat razítko','kalendare':'Poptat kalendář'}
inks=[('zelená','#1f9b4c'),('červená','#d8261e'),('světle modrá','#45a5e0'),('tmavě modrá','#1d3f8f'),('tyrkysová','#11a5a6'),('vínová','#7b1f3a'),('oranžová reflexní','#ff6a13')]
S='S vaší fotkou'
gift_groups=[  # (skupina, [(název, obrázek, celá fotka?, štítek)])
('Kalendáře, puzzle a hry',[('Fotopuzzle','foto-puzzle',1,'A5 až A0'),('Magnetické puzzle','magnet-puzzle',1,S),('Puzzle ve tvaru srdce','srdce-puzzle',0,S),('Fotopexeso','fotopexeso',0,S)]),
('Hrnky a nádobí',[('Fotohrnek bílý','fotohrnek-bily',0,S),('Fotohrnek barevný','fotohrnek-barevny',0,S),('Fotohrnek skleněný','fotohrnek-skleneny',0,'Matný nebo čirý'),('Magický hrnek','hrnek_magic',0,'Fotka se objeví po nalití'),('Hrnek s ouškem zvířátka','fotohrnek-zviratko',0,S),('Hrnek JUMBO','fotohrnek-jumbo',0,'0,4 l'),('Hrnek metalizovaný','fotohrnek-metalizovany',0,S),('Hrnek srdce','fotohrnek-srdce',0,S),('Půllitr keramický','pullitr-keramicky',0,S),('Půllitr skleněný','pullitr-skleneny',0,S),('Talíř se stojánkem','talir',0,S)]),
('Textil a polštářky',[('Fototričko','fototricko',0,S),('Dětské fototričko','fototricko-detske',0,S),('Kšiltovka','ksiltovka',0,S),('Kalhotky','kalhotky',0,S),('Boxerky','boxerky',0,S),('Fotobryndák','fotobryndak',0,S),('Fotopolštářek','fotopolstarek-1',0,S),('Polštářek srdce','fotopolstarek',0,S)]),
('Další dárky',[('Fotohodiny','fotohodiny',0,S),('Fotopokladnička','fotopokladnicka',0,S),('Sněžítko','snezitko',0,S),('Podložka pod myš','podlozka',0,S),('Tužkounek','tuzkounek',0,S),('Tabatěrka','tabaterka',0,S),('Zrcátko','zrcatko',0,S),('Kámen','kamen',0,S)]),
]
gift_count=sum(len(f) for _,f in gift_groups)
gifts=[('Fotohrnky','fotohrnek-bily',0),('Magické hrnky','hrnek_magic',0),('Fotopolštářky','fotopolstarek-1',0),('Fotopuzzle','foto-puzzle',1),('Fotohodiny','fotohodiny',0),('Fotopokladničky','fotopokladnicka',0),('Fototrička','fototricko',0),('Sněžítka','snezitko',0)]
opts=['Kopírování černobíle','Kopírování barevně','Jednobarevný tisk letáků','Velkoformátový tisk','Skenování','Laminování','Vazby, diplomové práce','Razítka','Vizitky, letáky, pozvánky','Kalendáře','Knižní desky','Grafické práce','Fotodárky','Něco jiného']

def vyrez(n):
    """Rozměry výřezu img/vyrez/<n>.png (šířka, výška) z hlavičky PNG."""
    import struct
    with open(f'img/vyrez/{n}.png','rb') as f: return struct.unpack('>II',f.read(24)[16:24])
def item(tag,name,price,img,s,full,w=417,h=370,href='#kalkulace'):
    if full:
        pic=f'<div class="ph full"><img src="img/{img}.jpg" width="{w}" height="{h}" alt="" loading="lazy"></div>'
        if img=='foto-puzzle':  # fotopuzzle: po najetí se dílky slétnou do celé fotky
            import random; rnd=random.Random(7); pcs=''
            for n in range(12):
                c,r=n%4,n//4
                pcs+=(f'<i style="--c:{c};--r:{r};--dx:{rnd.choice([-1,1])*rnd.randint(18,60)}%;--dy:{rnd.choice([-1,1])*rnd.randint(18,70)}%;'
                      f'--rot:{rnd.randint(-35,35)}deg;--d:{rnd.randint(0,9)}"></i>')
            pic=f'<div class="ph full"><span class="foil pz"><img src="img/{img}.jpg" width="{w}" height="{h}" alt="" loading="lazy"><span class="pcs" aria-hidden="true">{pcs}</span></span></div>'
        if img=='lamino':  # laminování: fotka „zatavená ve fólii“, po najetí přeběhne odlesk
            pic=f'<div class="ph full"><span class="foil"><img src="img/{img}.jpg" width="{w}" height="{h}" alt="" loading="lazy"><i class="gloss" aria-hidden="true"></i></span></div>'
    else:
        vw,vh=vyrez(img)  # malé výřezy (dárky) zvětšíme jen mírně, aby zůstaly ostré
        one=f'<img src="img/vyrez/{img}.png" width="{vw}" height="{vh}" style="width:{round(min(vw*1.5,420))}px" alt="" loading="lazy"'
        if img=='hrnek_magic':  # magický hrnek: černá kopie se po najetí „ohřeje“ a odhalí fotku
            pic=f'<div class="ph magic">{one}>{one} class="cold" aria-hidden="true"><i class="steam" aria-hidden="true"></i></div>'
        elif img=='kalendare':  # dva kalendáře: po najetí se spodní list přetočí přes vazbu
            def kal(n,x,y,w,h,vaz):  # pozice v původním výřezu 352×339, vaz = výška vazby v %
                k=vaz/(100-vaz)
                return (f'<span class="kal" style="left:{x/3.52:.2f}%;top:{y/3.39:.2f}%;width:{w/3.52:.2f}%;height:{h/3.39:.2f}%">'
                        f'<img src="img/vyrez/{n}.png" width="{w}" height="{h}" alt="" loading="lazy">'
                        f'<span class="sheet" style="top:{vaz}%"><img src="img/vyrez/{n}.png" width="{w}" height="{h}" alt="" loading="lazy" style="top:-{k*100:.2f}%;height:{(1+k)*100:.2f}%"></span></span>')
            pic=f'<div class="ph"><span class="cal-pair">{kal("kal-l",0,5,166,285,35)}{kal("kal-r",189,54,163,285,36)}</span></div>'
        elif img=='kopirovani':  # kopírka: po najetí přejede světlo skeneru
            pic=f'<div class="ph scan">{one}><i class="beam" aria-hidden="true"></i></div>'
        else: pic=f'<div class="ph">{one}></div>'
    return (f'<li><a class="item" href="{href}" data-service="{s}">{pic}'
            f'<p class="tag up">{tag}</p><h3 class="up">{name}</h3><p class="price">{price}</p></a></li>')
servH=''.join(item(*x,href=page_of[x[3]]+'.html') for x in services)
giftH=item('Z vašich fotek','Kalendáře',kal[2],'kalendare','Kalendáře',0,href='kalendare.html')+''.join(item('S vaší fotkou',n,'na dotaz',i,'Fotodárky',f,244,142,'fotodarky.html') for n,i,f in gifts[:4] if i!='hrnek_magic')
inkH=''.join(f'<li><i style="background:{c}"></i>{n}</li>' for n,c in inks)
monoH='<section class="mono panel" aria-labelledby="mono"><div><p class="tag up">Levnější varianta tisku</p><h2 id="mono">Levné letáky jednou barvou</h2><p>Kromě plnobarevného tisku tiskneme i jednou barvou. Je to cenově velmi výhodné a hodí se na rychlé letáky ve větším množství.</p><a class="btn up" href="index.html?sluzba=Jednobarevn%C3%BD%20tisk%20let%C3%A1k%C5%AF#kalkulace">Poptat letáky</a></div><ul class="inks" aria-label="Barvy jednobarevného tisku">'+inkH+'</ul></section>'
moreH=''.join(f'<li><a href="{h}" data-service="{s}"><span>{t}</span><span>{p}</span></a></li>' for t,p,s,h in more)
days=['Pondělí','Úterý','Středa','Čtvrtek','Pátek','Sobota','Neděle']
rows=''.join(f'<tr data-day="{(n+1)%7}"><th scope="row">{d}<span class="chip">dnes</span></th><td>{"8:00–17:00" if n<5 else "zavřeno"}</td></tr>' for n,d in enumerate(days))
mapa='https://www.google.com/maps/search/?api=1&amp;query=Dobrovsk%C3%A9ho+3%2C+Vy%C5%A1kov'

pickJS=open('pick.js',encoding='utf-8').read()
html=f'''<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KL kopicentrum Vyškov – kopírování, tisk, vazby a razítka</title>
<meta name="description" content="Kopírování, velkoformátový tisk do A0, vazby diplomových prací, laminování a expresní razítka. Dobrovského 3, Vyškov. Po–Pá 8:00–17:00.">
<meta name="theme-color" content="#1d1d1b">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<!-- Vygenerováno z build.py – upravujte tam. -->
<a class="skip" href="#obsah">Přejít na obsah</a>
<header><div class="wrap">
<a class="logo" href="index.html"><img src="img/logo-docasne.png" width="380" height="108" alt="KL kopicentrum"></a>
<nav class="up" aria-label="Hlavní"><a href="#sluzby">Služby</a><a href="fotodarky.html">Fotodárky</a><a href="cenik.html">Ceník</a><a href="#kontakt">Kontakt</a></nav>
<a class="tel up" href="tel:+420517333493">tel. 517 333 493</a>
</div></header>
<main id="obsah">
<section class="hero" aria-labelledby="h1">
<img class="ph" src="img/vyrez/kopirovani.png" width="385" height="364" alt="">
<img class="ph" src="img/vyrez/vazba.png" width="262" height="261" alt="">
<img class="ph" src="img/vyrez/tisk.png" width="408" height="310" alt="">
<img class="ph" src="img/vyrez/razitka.png" width="358" height="312" alt="">
<div class="panel"><h1 id="h1">Kopírování a tisk <em>až do A0</em> na počkání</h1>
<p class="fact">Černobílá kopie A4 <b>od 2 Kč</b></p>
<a class="btn up" href="#kalkulace">Spočítat cenu zakázky</a>
<small id="stav"><span class="dot"></span><span>Dobrovského 3, Vyškov · Po–Pá 8:00–17:00</span></small></div>
</section>
<p class="facts up wrap"><span>Barevně i černobíle</span><span>A4 až A0</span><span>Razítka do 24 h</span><span>Vazby diplomových prací</span><span>Laminování</span></p>
<div class="wrap">
<div class="cats">
<a class="cat" href="#sluzby"><img src="img/vyrez/tisk.png" width="408" height="310" alt=""><span class="up">Kopírování a tisk</span></a>
<a class="cat" href="#diplomky"><img src="img/vyrez/diplomky.png" width="393" height="337" alt=""><span class="up">Vazby a diplomky</span></a>
<a class="cat" href="fotodarky.html"><img src="img/vyrez/fotohrnek-bily.png" width="136" height="132" alt="" class="sm"><span class="up">Fotodárky</span></a>
</div>
<section aria-labelledby="sluzby"><h2 class="h2" id="sluzby">Naše služby</h2>
<ul class="grid">{servH}</ul>
<ul class="more">{moreH}</ul>
<p class="center"><a class="btn line up" href="cenik.html">Celý ceník</a></p></section>
</div>
<section class="wrap split" id="diplomky" aria-labelledby="dip">
<div class="pic"><img src="img/vyrez/diplomky.png" width="393" height="337" alt="Diplomová práce v černých deskách a vzorník barev" loading="lazy"></div>
<div class="panel"><h2 id="dip">Diplomku vytiskneme i&nbsp;svážeme</h2><p>Vyberete si černé, modré nebo bordó desky a potisk zlatý, stříbrný nebo barevný, 100&nbsp;Kč za řádek. Pošlete nám soubor a termín, cenu potvrdíme e-mailem.</p><a class="btn up" href="diplomove-prace.html">Více o diplomkách</a></div>
</section>
<section class="wrap" aria-labelledby="darky"><h2 class="h2" id="darky">Fotodárky</h2>
<p class="lead">Přineste oblíbený snímek a vyberte, na co ho natiskneme.</p>
<ul class="grid">{giftH}</ul>
<p class="center"><a class="btn up" href="fotodarky.html">Všech {gift_count} fotodárků</a></p></section>
<section id="kalkulace" aria-labelledby="calc"><div class="wrap"><div class="calc panel">
<div class="side"><h2 id="calc">Kalkulace ceny</h2>
<p>Napište, co potřebujete, a cenu vám pošleme e-mailem. Nebo zavolejte na zákaznickou linku.</p>
<a class="big" href="tel:+420517333493">517 333 493</a><a class="u" href="mailto:info@copyvyskov.cz">info@copyvyskov.cz</a></div>
<div><form id="form">
<label class="up f-nm">Jméno<input name="jmeno" autocomplete="name" required></label>
<label class="up f-tel">Telefon<input name="telefon" type="tel" autocomplete="tel" inputmode="tel" required></label>
<div class="pick f-srv"><span class="up" id="srv-l">Služba</span>
<select name="sluzba" hidden tabindex="-1" aria-hidden="true">{''.join(f'<option>{o}</option>' for o in opts)}</select>
<div class="printer"><span class="pr-in" aria-hidden="true"></span>
<button type="button" class="pick-btn" aria-haspopup="listbox" aria-expanded="false" aria-labelledby="srv-l srv-v"><span class="pick-val" id="srv-v">{opts[0]}</span><span class="pr-led" aria-hidden="true"></span><span class="pr-slot" aria-hidden="true"></span></button>
<div class="pick-tray"><ul class="pick-list" role="listbox" tabindex="-1" aria-labelledby="srv-l">{''.join(f'<li role="option" id="srv-{i}" data-v="{o}" style="--i:{i}">{o}</li>' for i,o in enumerate(opts))}</ul></div></div></div>
<label class="up">Kusů<input name="pocet" type="number" min="1" value="1" inputmode="numeric" required></label>
<label class="up wide">Co potřebujete<textarea name="zprava" required placeholder="Formát, papír, barevně nebo černobíle, termín…"></textarea></label>
<div class="wide"><button class="btn up">Poslat poptávku</button></div>
<small class="wide">Otevře se váš e-mail s vyplněnou zprávou, soubory přiložíte k ní.</small>
</form></div>
</div></div></section>
<section class="wrap" aria-labelledby="kontakt"><h2 class="h2" id="kontakt">Kde nás najdete</h2>
<div class="visit">
<div><address>Dobrovského 3<br>682 01 Vyškov</address><a class="btn line up" href="{mapa}" target="_blank" rel="noopener">Ukázat na mapě</a>
<p class="rengl">Jsme i <a class="u" href="http://www.rengl.cz/ceniky/mesto.php?id=99" target="_blank" rel="noopener">sběrné místo pro příjem plakátů Rengl</a>.</p></div>
<div class="shop"><img src="img/provozovna.jpg" width="217" height="176" alt="Výloha KL kopicentra" loading="lazy"></div>
<div id="doba"><table><caption>Otevírací doba</caption>{rows}</table>
<p class="note">Polední pauzu si bereme mezi 11:00 a 14:00, v tu dobu raději předem zavolejte.</p>
<p class="note">O prázdninách: Po–Pá 9:00–16:00.</p></div>
</div></section>
</main>
<footer><div class="wrap">
<div><h2>KL kopicentrum</h2><p>Dobrovského 3<br>682 01 Vyškov<br>IČO 65374142</p></div>
<div><h2>Služby</h2><a href="#sluzby">Všechny služby</a><a href="fotodarky.html">Fotodárky</a><a href="cenik.html">Ceník</a></div>
<div><h2>Kontakt</h2><a href="tel:+420517333493">517 333 493</a><a href="mailto:info@copyvyskov.cz">info@copyvyskov.cz</a><a href="#doba">Otevírací doba</a></div>
<p class="copy">© 2012–2026 KL KOPICENTRUM</p></div></footer>
<script>
{pickJS}
document.querySelector('[data-day="'+new Date().getDay()+'"]').classList.add('today');
const f=document.getElementById('form');
document.querySelectorAll('[data-service]').forEach(a=>a.addEventListener('click',()=>setSrv(a.dataset.service)));
const q=new URLSearchParams(location.search),dar=q.get('dar');if(q.get('sluzba'))setSrv(q.get('sluzba'));if(dar){{setSrv('Fotodárky');f.zprava.value='Fotodárek: '+dar+'\\n'}}
f.addEventListener('submit',e=>{{e.preventDefault();
location.href='mailto:info@copyvyskov.cz?subject='+encodeURIComponent('Poptávka: '+f.sluzba.value)+'&body='+encodeURIComponent('Jméno: '+f.jmeno.value+'\\r\\nTelefon: '+f.telefon.value+'\\r\\nSlužba: '+f.sluzba.value+'\\r\\nPočet kusů: '+f.pocet.value+'\\r\\n\\r\\n'+f.zprava.value);}});
// Otevřeno, nebo zavřeno – podle času ve Vyškově. O prázdninách (červenec a srpen) Po–Pá 9–16.
const d=new Date(new Date().toLocaleString('en-US',{{timeZone:'Europe/Prague'}})),w=d.getDay(),m=d.getHours()*60+d.getMinutes();
const leto=[6,7].includes(d.getMonth()),od=leto?9:8,do_=leto?16:17,open=w>0&&w<6&&m>=od*60&&m<do_*60,pauza=open&&m>=660&&m<840;
if(leto){{document.querySelector('#doba caption').textContent='Otevírací doba o prázdninách';document.querySelectorAll('#doba td').forEach((t,i)=>{{if(i<5)t.textContent='9:00–16:00'}})}}
const st=document.getElementById('stav');st.classList.toggle('open',open);
st.lastChild.textContent='Dobrovského 3, Vyškov · '+(pauza?`dnes do ${{do_}}:00, mezi 11 a 14 bývá polední pauza`:open?`dnes otevřeno do ${{do_}}:00`:'teď zavřeno, otevíráme '+((w>0&&w<6&&m<od*60)?'dnes':(w>=1&&w<=4)?'zítra':'v pondělí')+` v ${{od}}:00`);
</script>
</body></html>'''
open('index.html','w',encoding='utf-8').write(html)

# --- cenik.html: stejná hlavička a patička, jiný obsah
def table(t,note,cols,rows):
    n=f'<p>{note}</p>' if note else '<p></p>'  # prázdný odstavec drží zarovnání v mřížce
    h=''.join(f'<th scope="col">{re.sub(r"([0-9–]+ ks)",r"<span>\1</span>",c)}</th>' for c in cols)
    body=''.join(f'<tr><th scope="row">{re.sub(r"^(.. |nad )([0-9]+) listů",lambda m:m[0].replace(" ","&nbsp;"),r[0])}</th>'+''.join(f'<td>{v}&nbsp;Kč</td>' for v in r[1:])+'</tr>' for r in rows)
    return f'<div class="price"><h3>{t}</h3>{n}<table><thead><tr><td></td>{h}</tr></thead><tbody>{body}</tbody></table></div>'
main=('<main id="obsah"><section class="hero small" aria-labelledby="h1"><div class="panel"><h1 id="h1">Ceník služeb</h1>'
      '<p>Platí od 3. 3. 2025. Potřebujete něco jiného nebo větší množství? <a class="u" href="#kalkulace">Napište si o kalkulaci</a>.</p></div></section>')
main+=''.join(f'<section class="wrap" aria-labelledby="c{i}"><h2 class="h2" id="c{i}">{g}</h2><div class="prices">{"".join(table(*t) for t in ts)}</div></section>' for i,(g,ts) in enumerate(CENIK))
main+='<p class="center wrap"><a class="btn up" href="#kalkulace">Spočítat cenu zakázky</a></p></main>'
p=re.sub(r'<main .*?</main>',lambda m:main,html,flags=re.S)
p=re.sub(r'<script>.*?</script>\n?','',p,flags=re.S)
p=re.sub(r'href="#(?!obsah)',r'href="index.html#',p)
p=re.sub(r'<title>.*?</title>','<title>Ceník – KL kopicentrum Vyškov</title>',p)
p=re.sub(r'(name="description" content=")[^"]*',r'\1Ceník kopírování, tisku, skenování, vazeb, laminování, vizitek a kalendářů v KL kopicentru Vyškov.',p)
p=p.replace('<a href="cenik.html">Ceník</a><a','<a href="cenik.html" aria-current="page">Ceník</a><a',1)
open('cenik.html','w',encoding='utf-8').write(p)

# --- fotodarky.html: všechny dárky po skupinách
from urllib.parse import quote
def ask(n): return f'index.html?dar={quote(n)}#kalkulace'
main=('<main id="obsah"><section class="hero small" aria-labelledby="h1"><div class="panel"><h1 id="h1">Fotodárky s&nbsp;vaší fotkou</h1>'
      f'<p>Vaši fotku natiskneme na {gift_count} druhů dárků. Klikněte na dárek, který se vám líbí, a pošlete nám poptávku, cenu potvrdíme e-mailem.</p></div></section>')
for i,(g,fs) in enumerate(gift_groups):
    gh=''.join(item(t,n,'Poptat',img,'Fotodárky',full,244,142,ask(n)) for n,img,full,t in fs)
    if i==0: gh=item('Nástěnné, stolní, kapesní','Kalendáře',kal[2],'kalendare','Kalendáře',0,href='kalendare.html')+gh
    main+=(f'<section class="wrap" aria-labelledby="g{i}"><h2 class="h2" id="g{i}">{g}</h2><ul class="grid">{gh}</ul>'
           +('<p class="tip"><b>Tip k puzzle:</b> hotové puzzle je z každé strany o 5&nbsp;mm menší, proto důležitou část fotky nedávejte blíž než 1–2&nbsp;cm k okraji.</p>' if i==0 else '')
           +'</section>')
main+='<p class="center wrap"><a class="btn up" href="#kalkulace">Poptat fotodárek</a></p></main>'
p=re.sub(r'<main .*?</main>',lambda m:main,html,flags=re.S)
p=re.sub(r'<script>.*?</script>\n?','',p,flags=re.S)
p=re.sub(r'href="#(?!obsah)',r'href="index.html#',p)
p=re.sub(r'<title>.*?</title>','<title>Fotodárky – KL kopicentrum Vyškov</title>',p)
p=re.sub(r'(name="description" content=")[^"]*',r'\1Fotohrnky, fotopuzzle, fototrička, polštářky, hodiny a další dárky s vaší fotkou. KL kopicentrum Vyškov.',p)
p=p.replace('<a href="fotodarky.html">Fotodárky</a><a href="cenik.html">Ceník</a><a href="index.html#kontakt">','<a href="fotodarky.html" aria-current="page">Fotodárky</a><a href="cenik.html">Ceník</a><a href="index.html#kontakt">',1)
open('fotodarky.html','w',encoding='utf-8').write(p)

# --- podstránky služeb (razitka.html, vazby.html …)
from urllib.parse import quote
tables={t[0]:t for _,ts in CENIK for t in ts}
for slug,p in pages.items():
    s=next(x for x in services+[kal] if x[3]==p['img'])
    if p.get('full'): pic=f'<div class="pic full"><img src="img/{p["img"]}.jpg" alt="" width="417" height="370"></div>'
    else:
        vw,vh=vyrez(p['img']); pic=f'<div class="pic"><img src="img/vyrez/{p["img"]}.png" width="{vw}" height="{vh}" alt=""></div>'
    ask=f'index.html?sluzba={quote(p["srv"])}#kalkulace'
    main=(f'<main id="obsah"><p class="crumbs wrap"><a href="index.html#sluzby">Služby</a> / {p["name"]}</p>'
          f'<section class="wrap split detail" aria-labelledby="h1">{pic}<div class="panel"><p class="tag up">{s[0]}</p><h1 id="h1">{p["h1"]}</h1>'
          f'<p>{p["intro"]}</p><p class="fact">Cena <b>{s[2]}</b></p>'
          f'<div class="acts"><a class="btn up" href="{ask}">{btn[slug]}</a><a class="btn line up" href="tel:+420517333493">517 333 493</a></div></div></section>'
          f'<section class="wrap" aria-labelledby="co"><h2 class="h2" id="co">Co umíme</h2><ul class="pts">{"".join(f"<li>{x}</li>" for x in p["pts"])}</ul></section>')
    if slug=='kopirovani': main+=monoH
    if p['ceny']:
        main+=f'<section class="wrap" aria-labelledby="ce"><h2 class="h2" id="ce">Ceny</h2><div class="prices">{"".join(table(*tables[t]) for t in p["ceny"])}</div><p class="center"><a class="btn line up" href="cenik.html">Celý ceník</a></p></section>'
    others=''.join(item(*x,href=page_of[x[3]]+'.html') for x in services if x[3]!=p['img'])
    main+=f'<section class="wrap" aria-labelledby="dalsi"><h2 class="h2" id="dalsi">Další služby</h2><ul class="grid">{others}</ul></section></main>'
    q=re.sub(r'<main .*?</main>',lambda m:main,html,flags=re.S)
    q=re.sub(r'<script>.*?</script>\n?','',q,flags=re.S)
    q=re.sub(r'href="#(?!obsah)',r'href="index.html#',q)
    q=re.sub(r'<title>.*?</title>',f'<title>{p["name"]} – KL kopicentrum Vyškov</title>',q)
    q=re.sub(r'(name="description" content=")[^"]*',lambda m:m[1]+re.sub('<[^>]+>','',p['intro']),q)
    open(f'{slug}.html','w',encoding='utf-8').write(q)
