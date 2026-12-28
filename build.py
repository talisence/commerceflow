MAIL='mailto:kurs@talisence.se?subject='
def head(t,d,cls=''):
    return f'''<!doctype html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="website"><meta property="og:locale" content="sv_SE"><meta property="og:image" content="https://talisence.github.io/commerceflow/delning.png">
<link rel="icon" href="ikon.svg"><link rel="stylesheet" href="style.css">
</head>
<body{cls}>
'''
NAME='<a class="name" href="index.html">CommerceFlow<small>av TaliSence</small></a>'
def top(cur):
    L=[('index.html','För butiker'),('byra.html','För byråer'),('presentation.html','Presentation')]
    return f'<header class="top"><div class="wrap">{NAME}<nav aria-label="Sidor">'+''.join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{n}</a>' for h,n in L)+f'</nav><a class="btn" href="{MAIL}Visa%20CommerceFlow">Boka visning</a></div></header>\n<main>\n'
FOOT='''</main>
<footer><div class="wrap"><p>CommerceFlow utvecklas av TaliSence AB, org.nr 559594-4991. <a href="https://talisence.se">talisence.se</a></p><p>Alla köp, kunder och belopp på sidan är påhittade. Shopify, PayPal och Fortnox är varumärken som tillhör respektive företag. TaliSence har inget samarbete med dem.</p></div></footer>
<script src="app.js"></script>
</body>
</html>
'''
GAME='''<div class="trail" data-game>
<h2>{h}</h2>
<p>{p}</p>
<div class="ledgers"><div><h3>Köp i butiken</h3><ol class="buys"></ol></div><div class="gap" aria-hidden="true"><svg></svg></div><div><h3>I utbetalningen</h3><ol class="bank"></ol></div></div>
<div class="sums"><div>Köp<b data-total></b></div><div>Avgifter<b data-fee></b></div><div>Till banken<b data-paid></b></div></div>
<div class="verdict"><p role="status">Klicka på köpet som du tror saknas.</p><button class="btn" type="button">Visa svaret</button></div>
</div>'''
def rng(n,lab,a,b,step,v): return f'<div class="field"><label for="{n}">{lab}<output data-o="{n}" for="{n}"></output></label><input type="range" id="{n}" name="{n}" min="{a}" max="{b}" step="{step}" value="{v}"></div>'
def calc(byra=False,h=12):
    l=rng('kunder','E-handelskunder hos er',1,60,1,15) if byra else '<fieldset class="field"><legend>Er butik</legend><div class="pick"><label><input type="radio" name="paket" value="en" checked>En butik</label><label><input type="radio" name="paket" value="flera">Flera länder eller bolag</label></div></fieldset>'
    l+=rng('tid','Tid ni lägger på att stämma av per månad',1,200 if byra else 80,1,h)+rng('lon','Vad en timme kostar er',250,900,25,400)
    per='<dt>Pris per ansluten kund</dt><dd data-r="per"></dd>' if byra else ''
    return f'''<div class="calc"><div>{l}</div><div class="answer"><p class="say" role="status"></p><div class="meter" aria-hidden="true"><i></i></div><p class="under"></p><dl><dt>Avstämningen kostar er i dag</dt><dd data-r="idag"></dd><dt>CommerceFlow per månad</dt><dd data-r="pris"></dd>{per}<dt>Dubbla värdet</dt><dd data-r="dubbel"></dd></dl><p class="fine">Det här är er egen uträkning, inte ett löfte. Vi har ännu inte mätt besparingen hos någon kund.</p></div></div>'''
PRICES='''<table class="prices"><tbody>
<tr><th scope="row">En butik</th><td>En nätbutik med försäljning i ett land och ett bolag.</td><td class="kr">990 kr<small>per månad</small></td></tr>
<tr><th scope="row">Flera länder eller bolag</th><td>Flera valutor, momssatser, butiker eller bolag.</td><td class="kr">3 990 kr<small>per månad</small></td></tr>
<tr><th scope="row">Redovisningsbyrå</th><td>Fem anslutna kunder ingår. Varje kund till kostar 249 kr.</td><td class="kr">1 990 kr<small>per månad</small></td></tr>
</tbody></table>'''
NOWNEXT='''<div class="two"><div><h3>Det här kan ni prova i dag</h3><ul><li>Läsa in filer från Shopify, PayPal och Fortnox</li><li>Följa ett köp från butiken till bokföringen</li><li>Se vad som är fel och vad ni ska göra</li><li>Se försäljning, valuta och moms per land</li></ul></div><div><h3>Det här bygger vi före start</h3><ul><li>Säker inloggning för varje kund</li><li>Åtskild lagring av kundernas uppgifter</li><li>Stöd för fler betaltjänster, till exempel Klarna</li><li>Direkta kopplingar, så att ni slipper filer</li></ul></div></div>'''
index=head('CommerceFlow: kom alla pengar fram?','Se vilka köp som saknas mellan butiken, banken och bokföringen, och vad du ska göra åt det.')+top('index.html')+f'''<div class="hero"><div class="wrap">
<div class="intro"><h1>Kom alla pengar fram?</h1><div><p class="lead">CommerceFlow följer varje köp från butiken till banken och bokföringen. Saknas något ser du vilket köp det gäller och vad du ska göra.</p><div class="row"><a class="btn" href="{MAIL}Visa%20CommerceFlow">Boka visning</a><a class="btn plain" href="https://talisence.github.io/commerceflow-lab/appen.html">Prova prototypen</a></div></div></div>
{GAME.format(h='Ett av köpen saknas i utbetalningen. Hittar du det?',p='Här är åtta köp och en utbetalning. Avgifterna är redan dragna, men summan är ändå för låg.')}
</div></div>
<section class="white"><div class="wrap"><h2>Fel som är lätta att missa</h2><p class="lead">Pengarna passerar fyra ställen. CommerceFlow visar var det tog stopp.</p>
<div class="faults"><div role="tablist" aria-label="Vanliga fel" aria-orientation="vertical"></div><div role="tabpanel" id="felpanel"></div></div></div></section>
<section id="rakna"><div class="wrap"><h2>Lönar det sig för er?</h2><p class="lead">Vårt mål är att ni ska spara minst dubbelt så mycket som ni betalar. Dra i reglagen och se vad det kräver.</p>
{calc()}</div></section>
<section class="white" id="pris"><div class="wrap"><h2>Priser</h2><p class="lead">Testpriser för de första kunderna, exklusive moms. AI-hjälp är frivillig och betalas separat, med ett tak som ni själva bestämmer.</p>{PRICES}</div></section>
<section><div class="wrap"><h2>Så långt har vi kommit</h2><p class="lead">CommerceFlow är en prototyp. Just nu formar vi tjänsten tillsammans med en pilotkund och tar inte in fler. Ni kan prova med påhittade köp redan i dag.</p>{NOWNEXT}</div></section>
<section class="white"><div class="wrap"><h2>Vanliga frågor</h2><div class="faq">
<details><summary>Behöver vi byta bokföringsprogram?</summary><p>Nej. CommerceFlow läser uppgifter och visar vad som inte stämmer. Ni fortsätter att bokföra som i dag.</p></details>
<details><summary>Ändrar CommerceFlow något i vår butik eller bokföring?</summary><p>Nej. Det är ni eller er redovisare som rättar felen.</p></details>
<details><summary>Vi har redan en koppling till Fortnox. Behövs det här ändå?</summary><p>Kanske inte. En koppling för över uppgifter. CommerceFlow kontrollerar att pengarna och bokföringen går ihop efteråt. Stämmer allt redan utan extra arbete behöver ni oss inte.</p></details>
<details><summary>Kan vi lägga in våra riktiga filer nu?</summary><p>Nej, inte ännu. Riktiga filer provas bara av vår pilotkund, efter ett skriftligt ja från företaget. Prova med de påhittade filerna tills säker inloggning och avtal finns på plats.</p></details>
<details><summary>Klarar ni Klarna?</summary><p>Inte ännu. Berätta gärna om ni använder Klarna, så vet vi vad som behövs mest.</p></details>
</div></div></section>
<section class="end"><div class="wrap"><h2>Se det med 20 minuter till övers</h2><p>Vi visar prototypen och frågar hur ni arbetar i dag. Ni behöver inte förbereda något.</p><div class="row"><a class="btn" href="{MAIL}Visa%20CommerceFlow">Boka visning</a><a class="btn plain" href="presentation.html">Öppna presentationen</a></div></div></section>
'''+FOOT
byra=head('CommerceFlow för redovisningsbyråer','Se vilka e-handelskunder som har något att lösa, och börja med den det gäller mest.')+top('byra.html')+f'''<div class="hero"><div class="wrap">
<div class="intro"><h1>Vilken kund behöver er i dag?</h1><div><p class="lead">Se vilka e-handelskunder som har pengar som inte går ihop. Börja där det är viktigast och lämna resten i fred.</p><div class="row"><a class="btn" href="{MAIL}CommerceFlow%20f%C3%B6r%20byr%C3%A5er">Boka visning</a></div></div></div>
<div class="trail" data-clients><h2>Åtta kunder, fyra har något att lösa</h2><p>Så är byråvyn tänkt. Den är inte byggd ännu, och kunderna är påhittade. Klicka på en kund för att se vad som är fel.</p>
<div class="swap" role="group" aria-label="Ordning"><button type="button" data-sort="0">I bokstavsordning</button><button type="button" data-sort="1">Störst belopp först</button></div><ul class="clients"></ul></div>
</div></div>
<section class="white"><div class="wrap"><h2>Vad varje fel betyder</h2><p class="lead">För varje fel visar CommerceFlow var pengarna tog stopp och vad nästa steg är.</p><div class="faults"><div role="tablist" aria-label="Vanliga fel" aria-orientation="vertical"></div><div role="tabpanel" id="felpanel"></div></div></div></section>
<section id="rakna"><div class="wrap"><h2>Räkna på er byrå</h2><p class="lead">Fem kunder ingår i 1 990 kr per månad. Varje kund till kostar 249 kr. Priserna är testpriser exklusive moms.</p>{calc(True,40)}</div></section>
<section class="white"><div class="wrap"><h2>Så långt har vi kommit</h2><p class="lead">I dag kan ni prova prototypen med en påhittad butik. Byråvyn formar vi tillsammans med de första byråerna.</p>{NOWNEXT}</div></section>
<section class="end"><div class="wrap"><h2>Hjälp oss att bygga rätt</h2><p>Berätta hur ni stämmer av era e-handelskunder i dag. Vi visar prototypen på 20 minuter.</p><div class="row"><a class="btn" href="{MAIL}CommerceFlow%20f%C3%B6r%20byr%C3%A5er">Boka visning</a><a class="btn plain" href="https://talisence.github.io/commerceflow-lab/appen.html">Prova prototypen</a></div></div></section>
'''+FOOT
st='<ul class="stations">'+''.join(f'<li{c}>{s}</li>' for s,c in (('Köp',''),('Betalning',''),('Bank',' class="bad"'),('Bokföring',' class="after"')))+'</ul>'
slides=[('dark','<h1>Kom alla pengar fram?</h1><p class="lead">CommerceFlow följer varje köp från butiken till banken och bokföringen.</p>'),
('','<h2>Hur vet ni i dag att allt stämmer?</h2><ul class="big"><li>Vem jämför utbetalningarna med köpen?</li><li>Hur lång tid tar det varje månad?</li><li>När hittade ni senast ett fel, och hur?</li></ul>'),
('','<h2>Pengarna passerar fyra ställen</h2>'+st+'<p class="lead">Varje ställe har sin egen lista. När ett belopp saknas måste någon leta i alla.</p>'),
('',GAME.format(h='Hittar ni köpet som saknas?',p='Åtta köp och en utbetalning. Avgifterna är redan dragna.')),
('','<h2>Ni får veta vad som är fel och vad ni ska göra</h2><ol class="big"><li>Lägg in filer från Shopify, PayPal och Fortnox.</li><li>CommerceFlow följer varje köp hela vägen.</li><li>Ni ser en sak i taget, med tydliga steg.</li></ol><p class="lead">CommerceFlow ändrar inget i butiken eller bokföringen.</p>'),
('','<h2>Lönar det sig för er?</h2>'+calc()),
('','<h2>Testpriser för de första kunderna</h2>'+PRICES+'<p class="lead">Exklusive moms. AI-hjälp är frivillig och betalas separat.</p>'),
('','<h2>Så kan vi komma i gång</h2><ol class="big"><li>Vi mäter er tid och era fel under en månad.</li><li>Ni testar med avtal och säker inloggning på plats.</li><li>Varje månad ser ni vad ni sparat och vad ni betalat.</li></ol><p class="lead">CommerceFlow är en prototyp i dag. Säker inloggning och direkta kopplingar byggs före start.</p>'),
('dark',f'<h2>Vad skulle ni vilja se först?</h2><p class="lead">Boka nästa möte på kurs@talisence.se.</p><div class="row end"><a class="btn" href="{MAIL}CommerceFlow%20n%C3%A4sta%20m%C3%B6te">Boka nästa möte</a></div>')]
pres=head('CommerceFlow: presentation för möten','Nio bilder att visa i ett säljmöte, med uträkning på plats.',' class="deck"')+'<main>'+''.join(f'<section class="slide {c}" aria-label="Bild {i}">{h}</section>\n' for i,(c,h) in enumerate(slides,1))+f'</main><div class="bar">{NAME}<span id="pos" class="num" role="status"></span><button class="btn plain full" id="full" type="button">Helskärm</button><button class="btn plain" id="prev" type="button">Bakåt</button><button class="btn" id="next" type="button">Nästa</button></div>\n<script src="app.js"></script>\n</body>\n</html>\n'
for n,t in (('index.html',index),('byra.html',byra),('presentation.html',pres)): open(n,'w',encoding='utf8',newline='\n').write(t)
