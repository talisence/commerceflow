'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const kr=n=>Math.round(n).toLocaleString('sv-SE')+' kr';
const el=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!=null)e.textContent=text;return e};
const tim=n=>n===1?'1 timme':n.toLocaleString('sv-SE',{maximumFractionDigits:1})+' timmar';

/* Testpriser, godkända 2026-12-27. Ändra dem bara här och i pristabellerna. */
const PRICE={en:()=>990,flera:()=>3990,byra:n=>1990+249*Math.max(0,n-5)};

/* Följ pengarna: påhittade köp. Avgiften är 2 % av köpen. */
const BUYS=[[1041,799],[1042,1295],[1043,449],[1044,2190],[1045,1490],[1046,649],[1047,995],[1048,1998]],LOST=1045,BANK=[1046,1042,1048,1041,1044,1047,1043];
function trail(root){
 const left=$('.buys',root),right=$('.bank',root),svg=$('svg',root),say=$('.verdict p',root),btn=$('.verdict .btn',root),amount=Object.fromEntries(BUYS);
 const total=BUYS.reduce((s,b)=>s+b[1],0),fee=Math.round(total*.02),paid=BANK.reduce((s,id)=>s+amount[id],0)-fee;
 $('[data-total]',root).textContent=kr(total);$('[data-fee]',root).textContent=kr(fee);$('[data-paid]',root).textContent=kr(paid);
 const intro=say.textContent;let tries=0;
 BUYS.forEach(([id,a])=>{const li=el('li'),b=el('button','slip');b.type='button';b.dataset.id=id;b.append(el('span','',id),el('span','',kr(a)));b.setAttribute('aria-label','Köp '+id+', '+kr(a));b.onclick=()=>guess(id,b);li.append(b);left.append(li)});
 BANK.forEach((id,i)=>{const li=el('li'),d=el('div','slip');d.append(el('span','','Rad '+(i+1)),el('span','',kr(amount[id])));li.append(d);right.append(li)});
 const H=46,y=i=>i*H+23;svg.setAttribute('viewBox','0 0 100 368');svg.setAttribute('preserveAspectRatio','none');
 BUYS.forEach(([id],i)=>{const j=BANK.indexOf(id),p=document.createElementNS('http://www.w3.org/2000/svg','path');
  p.setAttribute('d',j<0?`M0 ${y(i)} H34`:`M0 ${y(i)} C50 ${y(i)} 50 ${y(j)} 100 ${y(j)}`);if(j<0)p.classList.add('lost');svg.append(p)});
 function solve(byUser){root.classList.add('found');const b=$(`[data-id="${LOST}"]`,root);b.classList.add('missing');
  say.textContent=(byUser?(tries===1?'Rätt på första försöket. ':'Rätt. '):'')+'Köp '+LOST+' på '+kr(amount[LOST])+' finns inte i utbetalningen. Öppna köpet i butiken, se om betalningen drogs och fråga sedan betaltjänsten var pengarna är.';btn.textContent='Börja om';btn.dataset.done='1'}
 function guess(id,b){if(btn.dataset.done)return;tries++;if(id===LOST)return solve(true);b.classList.add('no');say.textContent='Nej, köp '+id+' på '+kr(amount[id])+' kom fram. Försök igen, eller låt CommerceFlow visa svaret.'}
 btn.onclick=()=>{if(!btn.dataset.done)return solve(false);delete btn.dataset.done;tries=0;root.classList.remove('found');$$('.slip',root).forEach(s=>s.classList.remove('no','missing'));say.textContent=intro;btn.textContent='Visa svaret'};
}

/* Fyra fel som prototypen hittar i övningsfilerna */
const S=['Köp','Betalning','Bank','Bokföring'];
const FAULTS=[
 {t:'Pengarna för ett köp saknas',at:1,h:'Köpet finns i butiken, men betalningen saknas',p:'Varan kan redan vara skickad. Utan en kontroll märks felet kanske först när någon går igenom hela månaden.',d:['Öppna köpet i butiken och se om betalningen drogs.','Skicka inte varan om den är kvar.','Fråga betaltjänsten om beloppet.']},
 {t:'En utbetalning är inte bokförd',at:3,h:'Pengarna skickades till banken, men finns inte i bokföringen',p:'Då stämmer inte banksaldot mot bokföringen. CommerceFlow visar vilken utbetalning och vilken dag det gäller.',d:['Titta på bankkontot och se om pengarna kom fram.','Be den som sköter bokföringen att bokföra utbetalningen.','Lägg in en ny fil från Fortnox och kontrollera igen.']},
 {t:'En kund har betalat två gånger',at:1,h:'Samma köp har två betalningar',p:'Kunden har rätt att få tillbaka den ena. Ju tidigare du ser det, desto lättare är det att lösa.',d:['Jämför de två betalningarna.','Betala tillbaka den som är för mycket.','Kontrollera att återbetalningen också blir bokförd.']},
 {t:'Momsen ser fel ut i ett land',at:0,h:'Momsen på köpen stämmer inte med landets momssats',p:'CommerceFlow visar vilka länder som behöver en titt. Du och din redovisare avgör vad som är rätt.',d:['Öppna landet och se vilka köp det gäller.','Kontrollera momsinställningen i butiken.','Stäm av med din redovisare innan du rättar.']}];
function faults(root){
 const list=$('[role=tablist]',root),panel=$('[role=tabpanel]',root);
 const show=i=>{const f=FAULTS[i];$$('[role=tab]',list).forEach((b,j)=>{b.setAttribute('aria-selected',j===i);b.tabIndex=j===i?0:-1});panel.setAttribute('aria-labelledby','fel'+i);
  const ul=el('ul','stations');S.forEach((s,j)=>{const li=el('li',j===f.at?'bad':j>f.at?'after':'',s);ul.append(li)});
  const ol=el('ol','do');f.d.forEach(x=>ol.append(el('li','',x)));panel.replaceChildren(ul,el('h3','',f.h),el('p','',f.p),ol)};
 FAULTS.forEach((f,i)=>{const b=el('button','',f.t);b.type='button';b.id='fel'+i;b.setAttribute('role','tab');b.setAttribute('aria-controls',panel.id);b.onclick=()=>show(i);
  b.onkeydown=e=>{const d={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(!d)return;e.preventDefault();const n=(i+d+FAULTS.length)%FAULTS.length;show(n);$('#fel'+n).focus()};list.append(b)});
 show(0);
}

/* Räkna på din egen tid */
function calc(root){
 const f=n=>$(`[name=${n}]:checked,[name=${n}][type=range]`,root);
 const run=()=>{const h=+f('tid').value,lon=+f('lon').value,n=f('kunder')?+f('kunder').value:0,plan=n?'byra':f('paket').value,p=PRICE[plan](n),need=p*2/lon,max=h*lon;
  $('[data-o=tid]',root).textContent=tim(h);$('[data-o=lon]',root).textContent=kr(lon);if(n)$('[data-o=kunder]',root).textContent=n;
  const ok=need<=h,say=$('.say',root),m=$('.meter',root);m.classList.toggle('short',!ok);$('i',m).style.width=(ok?need/h*100:100)+'%';
  say.textContent=ok?`CommerceFlow behöver ta bort ${tim(Math.ceil(need*10)/10)} av era ${tim(h)} för att ge dubbla värdet.`:`Med ${tim(h)} i månaden når ni inte dubbla värdet. Då är priset för högt för er i dag.`;
  $('.under',root).textContent=ok?`Blått visar tiden som behöver försvinna, ${Math.round(need/h*100)} % av det ni lägger i dag.`:`Det skulle krävas ${tim(Math.ceil(need*10)/10)} i månaden.`;
  $('[data-r=idag]',root).textContent=kr(max);$('[data-r=pris]',root).textContent=kr(p);$('[data-r=dubbel]',root).textContent=kr(p*2);
  const per=$('[data-r=per]',root);if(per)per.textContent=kr(p/n)};
 root.addEventListener('input',run);run();
}

/* Byråvyn: påhittade kunder */
const CLIENTS=[['Butik Ask',0,0,[]],['Butik Björk',3,4180,['2 utbetalningar är inte bokförda','1 kund har betalat två gånger']],['Butik Cypress',0,0,[]],['Butik En',1,649,['Pengarna för ett köp saknas']],['Butik Fura',0,0,[]],['Butik Gran',6,12940,['4 köp saknar betalning','Momsen behöver en titt i Tyskland','1 utbetalning har fel belopp i bokföringen']],['Butik Hassel',0,0,[]],['Butik Idegran',2,1890,['2 återbetalningar är inte bokförda']]];
function clients(root){
 const ul=$('.clients',root);
 const draw=sorted=>{const rows=sorted?[...CLIENTS].sort((a,b)=>b[2]-a[2]):CLIENTS;ul.replaceChildren(...rows.map(([n,c,s,w])=>{const li=el('li'),b=el('button');b.type='button';b.setAttribute('aria-expanded','false');
   b.append(el('span','',n),el('span','st'+(c?' bad':''),c?(c===1?'1 sak att lösa':c+' saker att lösa'):'Allt stämmer'),el('span','sum',c?kr(s):''));
   const d=el('div','sub');d.hidden=true;if(w.length){const x=el('ul');w.forEach(t=>x.append(el('li','',t)));d.append(x)}else d.textContent='Köp, betalningar, bank och bokföring går ihop.';
   b.onclick=()=>{d.hidden=!d.hidden;b.setAttribute('aria-expanded',!d.hidden)};li.append(b,d);return li}));
  $$('.swap button',root).forEach(b=>b.setAttribute('aria-pressed',(b.dataset.sort==='1')===sorted))};
 $$('.swap button',root).forEach(b=>b.onclick=()=>draw(b.dataset.sort==='1'));draw(false);
}

/* Mötesbilderna */
function deck(){
 const s=$$('.slide');let i=Math.min(s.length,Math.max(1,parseInt(location.hash.slice(1))||1))-1;
 const go=n=>{i=Math.max(0,Math.min(s.length-1,n));s.forEach((x,j)=>x.classList.toggle('on',j===i));$('#pos').textContent=(i+1)+' av '+s.length;$('#prev').disabled=i===0;$('#next').disabled=i===s.length-1;history.replaceState(null,'','#'+(i+1))};
 $('#prev').onclick=()=>go(i-1);$('#next').onclick=()=>go(i+1);$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
 addEventListener('hashchange',()=>go((parseInt(location.hash.slice(1))||1)-1));
 addEventListener('keydown',e=>{if(e.target.closest('input,button,a')&&e.key===' ')return;if(e.target.matches('input'))return;if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();go(i+1)}if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();go(i-1)}});go(i);
}
$$('.trail[data-game]').forEach(trail);$$('.faults').forEach(faults);$$('.calc').forEach(calc);$$('[data-clients]').forEach(clients);if($('.deck'))deck();
