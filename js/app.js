"use strict";
(function(){
var BRL=new Intl.NumberFormat("pt-BR",{style:"currency",currency:"BRL",minimumFractionDigits:0,maximumFractionDigits:2});
var money=function(v){return BRL.format(v)};
var esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})};
var $=function(s,r){return (r||document).querySelector(s)};
function toast(t){var el=$("#toast");if(!el)return;el.textContent=t;el.className="toast on";clearTimeout(toast.h);toast.h=setTimeout(function(){el.className="toast"},2200)}
function copy(t){var ok=function(){toast("Texto copiado")};
  try{navigator.clipboard.writeText(t).then(ok,fb)}catch(e){fb()}
  function fb(){var a=document.createElement("textarea");a.value=t;a.style.cssText="position:fixed;opacity:0";document.body.appendChild(a);a.select();try{document.execCommand("copy");ok()}catch(e){toast("Selecione e copie o texto")}a.remove()}}
function store(key,def){try{var v=localStorage.getItem(key);return v?JSON.parse(v):def}catch(e){return def}}
function save(key,v){try{localStorage.setItem(key,JSON.stringify(v))}catch(e){}}

/* menu */
var bg=$(".burger"),dr=$(".drawer");
if(bg&&dr)bg.addEventListener("click",function(){var on=dr.classList.toggle("on");bg.setAttribute("aria-expanded",on)});

/* ===== SITES: cardápio com pedido pelo WhatsApp ===== */
function demoSites(root){
  var items=[{n:"Brigadeiro gourmet (caixa com 6)",p:24},{n:"Bolo no pote",p:12},{n:"Torta de limão (fatia)",p:9}];
  var q=items.map(function(){return 0});
  function draw(){
    var tot=0,lines=[];
    items.forEach(function(it,i){tot+=q[i]*it.p;if(q[i])lines.push(q[i]+"x "+it.n)});
    root.innerHTML='<span class="badge">Exemplo interativo</span><h3>Cardápio da "Doces da Ana" (loja fictícia)</h3><p class="small" style="margin-bottom:8px">Monte um pedido e veja a mensagem que chegaria no WhatsApp da loja.</p>'
     +items.map(function(it,i){return '<div class="li"><div><b>'+esc(it.n)+'</b><span class="sub">'+money(it.p)+'</span></div><div class="qty"><button data-i="'+i+'" data-d="-1" aria-label="Tirar um">−</button><span>'+q[i]+'</span><button data-i="'+i+'" data-d="1" aria-label="Adicionar um">+</button></div></div>'}).join("")
     +'<div class="li"><b>Total</b><b style="font-size:22px;color:var(--org)">'+money(tot)+'</b></div>'
     +(lines.length?'<div class="wa">Olá! Quero fazer um pedido:\n'+esc(lines.join("\n"))+'\nTotal: '+money(tot)+'\nPode confirmar para mim?</div><p class="small" style="margin-top:8px">No site real, o botão abre o WhatsApp da loja já com esta mensagem pronta.</p>':'<p class="small">Toque no + para escolher os produtos.</p>');
  }
  root.addEventListener("click",function(e){var b=e.target.closest("button[data-i]");if(!b)return;var i=+b.dataset.i;q[i]=Math.max(0,q[i]+ +b.dataset.d);draw()});
  draw();
}

/* ===== APPS: estoque que guarda os dados no aparelho ===== */
function demoApps(root){
  var KEY="rw-estoque-v1";
  var seed=[{n:"Esmalte",q:12,m:5},{n:"Algodão (pacote)",q:3,m:4},{n:"Lixa descartável",q:20,m:8},{n:"Luvas (caixa)",q:6,m:3}];
  var st=store(KEY,seed);
  function draw(){
    var low=st.filter(function(x){return x.q<=x.m}).length;
    root.innerHTML='<span class="badge">Exemplo interativo</span><h3>Controle de estoque</h3><p class="small" style="margin-bottom:8px">Registre o que saiu e o que chegou. Recarregue a página: os números continuam, porque ficam guardados neste aparelho.</p>'
     +st.map(function(x,i){var lo=x.q<=x.m;return '<div class="li"><div><b>'+esc(x.n)+'</b><span class="sub">mínimo: '+x.m+'</span> '+(lo?'<span class="pill r">Repor</span>':'<span class="pill g">Ok</span>')+'</div><div class="qty"><button data-i="'+i+'" data-d="-1" aria-label="Saiu um">−</button><span>'+x.q+'</span><button data-i="'+i+'" data-d="1" aria-label="Chegou um">+</button></div></div>'}).join("")
     +'<div class="li"><span>'+(low?low+' item(ns) para repor':'Tudo em dia')+'</span><button class="btn sm ghost" data-reset="1">Voltar ao exemplo</button></div>';
  }
  root.addEventListener("click",function(e){
    var r=e.target.closest("[data-reset]");if(r){st=JSON.parse(JSON.stringify(seed));save(KEY,st);draw();return}
    var b=e.target.closest("button[data-i]");if(!b)return;var i=+b.dataset.i;st[i].q=Math.max(0,st[i].q+ +b.dataset.d);save(KEY,st);draw();
  });
  draw();
}

/* ===== IA: previsão e textos ===== */
function demoIA(root){
  var W=[820,860,790,910,950,930,1010,1040,1000,1090];
  var n=W.length,sx=0,sy=0,sxx=0,sxy=0;
  W.forEach(function(y,i){var x=i+1;sx+=x;sy+=y;sxx+=x*x;sxy+=x*y});
  var b=(n*sxy-sx*sy)/(n*sxx-sx*sx),a=(sy-b*sx)/n,ss=0;
  W.forEach(function(y,i){var r=y-(a+b*(i+1));ss+=r*r});
  var sd=Math.sqrt(ss/(n-2)),F=[],tot=0;
  for(var k=1;k<=4;k++){var v=a+b*(n+k);F.push({v:v,lo:v-1.28*sd,hi:v+1.28*sd});tot+=v}
  var last4=W.slice(-4).reduce(function(s,v){return s+v},0);
  var Wd=360,H=190,l=40,r=24,t=14,bt=26,ymin=700,ymax=1300;
  var X=function(i){return l+(i-1)/13*(Wd-l-r)},Y=function(v){return t+(ymax-v)/(ymax-ymin)*(H-t-bt)};
  var s='<svg class="chart" viewBox="0 0 '+Wd+' '+H+'" role="img" aria-label="Vendas semanais e previsão das próximas 4 semanas">';
  [700,850,1000,1150,1300].forEach(function(v){s+='<line class="g" x1="'+l+'" x2="'+(Wd-r)+'" y1="'+Y(v)+'" y2="'+Y(v)+'"/><text x="'+(l-6)+'" y="'+(Y(v)+3)+'" text-anchor="end">'+v+'</text>'});
  [1,5,10,14].forEach(function(i){s+='<text x="'+X(i)+'" y="'+(H-8)+'" text-anchor="middle">Sem '+i+'</text>'});
  var poly=[[X(10),Y(a+b*10)]];F.forEach(function(p,k){poly.push([X(11+k),Y(p.hi)])});for(var k2=3;k2>=0;k2--)poly.push([X(11+k2),Y(F[k2].lo)]);
  s+='<polygon points="'+poly.map(function(p){return p[0].toFixed(1)+","+p[1].toFixed(1)}).join(" ")+'" fill="#fb923c" opacity=".2"/>';
  s+='<polyline fill="none" stroke="#a78bfa" stroke-width="2.6" stroke-linejoin="round" points="'+W.map(function(v,i){return X(i+1).toFixed(1)+","+Y(v).toFixed(1)}).join(" ")+'"/>';
  W.forEach(function(v,i){s+='<circle cx="'+X(i+1)+'" cy="'+Y(v)+'" r="3" fill="#a78bfa"/>'});
  var fl=[[X(10),Y(W[9])]].concat(F.map(function(p,k){return [X(11+k),Y(p.v)]}));
  s+='<polyline fill="none" stroke="#fb923c" stroke-width="2.6" stroke-dasharray="2 6" stroke-linecap="round" points="'+fl.map(function(p){return p[0].toFixed(1)+","+p[1].toFixed(1)}).join(" ")+'"/>';
  F.forEach(function(p,k){s+='<circle cx="'+X(11+k)+'" cy="'+Y(p.v)+'" r="3.6" fill="#12081f" stroke="#fb923c" stroke-width="2"/>'});
  s+='<text x="'+X(2)+'" y="'+(Y(W[1])+20)+'" style="fill:#a78bfa;font-weight:800;font-size:11px">Vendas reais</text><text x="'+X(10.6)+'" y="'+(Y(F[1].hi)-8)+'" style="fill:#fb923c;font-weight:800;font-size:11px">Previsão</text></svg>';
  var pct=(tot/last4-1)*100;
  var fc='<span class="badge">Exemplo com dados fictícios</span><h3>Previsão de vendas</h3><p class="small" style="margin-bottom:8px">Calculada a partir de 10 semanas de vendas de uma loja fictícia.</p>'+s
   +'<div class="tiles"><div class="tile"><small>Próx. 4 semanas</small><b>'+money(Math.round(tot))+'</b></div><div class="tile g"><small>Tendência</small><b>'+(pct>=0?"+":"")+pct.toFixed(0)+'%</b></div><div class="tile"><small>Semana 14</small><b style="font-size:14px;white-space:normal">'+Math.round(F[3].lo)+' a '+Math.round(F[3].hi)+'</b></div></div>'
   +'<p class="note">A faixa laranja é onde as vendas devem ficar na maior parte das vezes. É uma estimativa por tendência, não uma garantia. Quanto mais histórico real, melhor.</p>';
  var P={brig:["brigadeiro gourmet",24],bolo:["bolo no pote",12],torta:["torta de limão",9]};
  var T={acolhedor:"Acolhedor",direto:"Direto",divertido:"Divertido"},K={legenda:"Legenda de post",resposta:"Resposta no WhatsApp",desc:"Descrição de produto"};
  var g={tipo:"legenda",prod:"brig",tom:"acolhedor",n:0};
  function gen(){
    var p=P[g.prod],nm=p[0],pr=money(p[1]),v=g.n%2;
    var X2={legenda:{acolhedor:["Feito com carinho para adoçar o seu dia 💜 "+nm.charAt(0).toUpperCase()+nm.slice(1)+" por "+pr+". Peça pelo WhatsApp, o link está na bio.","Um agrado para você, do jeito que merece 💜 "+nm.charAt(0).toUpperCase()+nm.slice(1)+": "+pr+". Chame no WhatsApp pelo link da bio."],
        direto:[nm.charAt(0).toUpperCase()+nm.slice(1)+" · "+pr+". Encomendas pelo WhatsApp, link na bio.",nm.charAt(0).toUpperCase()+nm.slice(1)+": "+pr+". Pedidos abertos esta semana."],
        divertido:["Quem resiste a "+nm+"? 😋 "+pr+". Corre no link da bio e faz o seu pedido!","Hoje o dia pede "+nm+" ✨ "+pr+". Link da bio, bora pedir?"]},
      resposta:{acolhedor:["Olá! Tudo bem? 💜 O "+nm+" custa "+pr+". Posso anotar o seu pedido? Para quando você precisa?","Oi! Que bom falar com você 💜 O "+nm+" é "+pr+". Me diga a quantidade e a data que eu já reservo."],
        direto:[nm.charAt(0).toUpperCase()+nm.slice(1)+": "+pr+". Quantas unidades e para quando?","Valor do "+nm+": "+pr+". Qual a quantidade e a data de entrega?"],
        divertido:["Oi, oi! 😄 O "+nm+" sai por "+pr+". Quantos vamos separar para você?","Boa escolha! ✨ "+nm.charAt(0).toUpperCase()+nm.slice(1)+" por "+pr+". Me diga quantos e para quando!"]},
      desc:{acolhedor:[nm.charAt(0).toUpperCase()+nm.slice(1)+" feito artesanalmente, com ingredientes selecionados e muito carinho. "+pr+".","Sabor caseiro em cada pedaço. "+nm.charAt(0).toUpperCase()+nm.slice(1)+" preparado na hora da encomenda. "+pr+"."],
        direto:[nm.charAt(0).toUpperCase()+nm.slice(1)+". Artesanal. "+pr+". Encomenda com antecedência.",nm.charAt(0).toUpperCase()+nm.slice(1)+" · feito sob encomenda · "+pr+"."],
        divertido:["Prepare-se: "+nm+" que vira vício 😍 "+pr+".","Um pedaço de felicidade: "+nm+" por "+pr+" ✨"]}};
    return X2[g.tipo][g.tom][v];
  }
  function opts(o,sel){return Object.keys(o).map(function(k){return '<option value="'+k+'"'+(k===sel?" selected":"")+'>'+esc(o[k])+'</option>'}).join("")}
  function draw(){
    var pr={};Object.keys(P).forEach(function(k){pr[k]=P[k][0].charAt(0).toUpperCase()+P[k][0].slice(1)});
    root.innerHTML='<div class="demo" style="margin-bottom:16px">'+fc+'</div><div class="demo"><span class="badge">Exemplo interativo</span><h3>Textos prontos</h3><p class="small" style="margin-bottom:10px">Escolha o que escrever e o tom. Aqui os textos vêm de modelos prontos; no projeto real, uma IA escreve a partir dos seus produtos e preços, e você revisa antes de publicar.</p>'
     +'<div class="f"><label for="gT">O que escrever</label><select id="gT">'+opts(K,g.tipo)+'</select></div><div class="two"><div class="f"><label for="gP">Produto</label><select id="gP">'+opts(pr,g.prod)+'</select></div><div class="f"><label for="gN">Tom</label><select id="gN">'+opts(T,g.tom)+'</select></div></div>'
     +'<div class="out" id="gO">'+esc(gen())+'</div><div class="acts"><button class="btn org sm" data-c="1">Copiar texto</button><button class="btn ghost sm" data-r="1">Gerar outra versão</button></div></div>';
  }
  root.addEventListener("change",function(e){var i=e.target.id;if(i==="gT")g.tipo=e.target.value;else if(i==="gP")g.prod=e.target.value;else if(i==="gN")g.tom=e.target.value;else return;g.n=0;draw()});
  root.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;if(b.dataset.c)copy($("#gO",root).textContent);else if(b.dataset.r){g.n++;draw()}});
  draw();
}

/* ===== PROSPECÇÃO: captação, lista e lembrete de retorno ===== */
function demoProsp(root){
  var leads=[{n:"Bianca F.",i:"Cardápio",s:"novo"},{n:"Daniela K.",i:"Encomenda",s:"respondido"}];
  var cl=[{n:"Camila R.",d:19,p:15,it:"bolo no pote"},{n:"Juliana M.",d:6,p:15,it:"brigadeiro gourmet"},{n:"Patrícia S.",d:30,p:20,it:"torta de limão"}];
  var open=null;
  function draw(){
    var late=cl.filter(function(c){return c.d>=c.p});
    root.innerHTML='<span class="badge">Exemplo interativo</span><h3>Captação de contatos</h3><p class="small" style="margin-bottom:10px">Assim a pessoa deixa o contato, autorizando o recebimento de mensagens.</p>'
     +'<form id="pf"><div class="two"><div class="f"><label for="pN">Nome</label><input id="pN" placeholder="Seu nome" required></div><div class="f"><label for="pW">WhatsApp</label><input id="pW" inputmode="tel" placeholder="(11) 90000-0000" required></div></div>'
     +'<div class="f"><label for="pI">Interesse</label><select id="pI"><option>Cardápio</option><option>Encomenda</option><option>Promoções</option></select></div>'
     +'<div class="f ck"><input type="checkbox" id="pA" required><label for="pA">Autorizo receber mensagens sobre pedidos e novidades. Posso pedir para sair quando quiser.</label></div><button class="btn org" type="submit">Quero receber</button></form>'
     +'<h3 style="margin-top:22px">Lista de contatos</h3>'+leads.map(function(l,i){var p=l.s==="novo"?'<span class="pill o">Novo</span>':l.s==="respondido"?'<span class="pill">Respondido</span>':'<span class="pill g">Virou cliente</span>';
        return '<div class="li"><div><b>'+esc(l.n)+'</b><span class="sub">'+esc(l.i)+'</span> '+p+'</div><div class="acts">'+(l.s==="novo"?'<button class="btn sm ghost" data-a="r" data-i="'+i+'">Respondi</button>':'')+(l.s!=="cliente"?'<button class="btn sm" data-a="c" data-i="'+i+'">Virou cliente</button>':'')+'</div></div>'}).join("")
     +'<h3 style="margin-top:22px">Lembretes de retorno</h3><p class="small">'+(late.length?late.length+' cliente(s) na hora de ser chamada(s).':'Ninguém para chamar hoje.')+'</p>'
     +cl.map(function(c,i){var l=c.d>=c.p;var m="Oi, "+c.n.split(" ")[0]+"! Tudo bem? Faz "+c.d+" dias do seu último pedido de "+c.it+". Quer repetir? Posso separar para você.";
        return '<div class="li" style="flex-direction:column;align-items:stretch"><div style="display:flex;justify-content:space-between;gap:10px"><div><b>'+esc(c.n)+'</b><span class="sub">último pedido há '+c.d+' dias · costuma voltar em '+c.p+'</span></div>'+(l?'<span class="pill r">Chamar</span>':'<span class="pill g">Em dia</span>')+'</div>'
        +(l?'<div class="acts" style="margin-top:8px"><button class="btn sm org" data-a="m" data-i="'+i+'">'+(open===i?"Fechar":"Mensagem pronta")+'</button></div>':'')
        +(open===i&&l?'<div class="out" style="margin:8px 0">'+esc(m)+'</div><div class="acts"><button class="btn sm" data-a="cp" data-t="'+esc(m)+'">Copiar texto</button></div>':'')+'</div>'}).join("")
     +'<p class="note">Mensagens só para quem autorizou ou já é cliente.</p>';
  }
  root.addEventListener("submit",function(e){e.preventDefault();leads.unshift({n:$("#pN",root).value.trim(),i:$("#pI",root).value,s:"novo"});toast("Contato recebido");draw()});
  root.addEventListener("click",function(e){var b=e.target.closest("button[data-a]");if(!b)return;var a=b.dataset.a,i=+b.dataset.i;
    if(a==="r")leads[i].s="respondido";else if(a==="c")leads[i].s="cliente";else if(a==="m")open=open===i?null:i;else if(a==="cp"){copy(b.dataset.t);return}
    draw()});
  draw();
}

/* ===== PAINEL FINANCEIRO ===== */
function demoPainel(root){
  var KEY="rw-painel-v1";
  var seed=[{d:"Vendas da semana 1",v:620,c:"Vendas"},{d:"Vendas da semana 2",v:710,c:"Vendas"},{d:"Encomenda de festa",v:380,c:"Encomendas"},{d:"Ingredientes",v:-340,c:"Ingredientes"},{d:"Embalagens",v:-90,c:"Embalagens"},{d:"Divulgação (impulsionar post)",v:-50,c:"Divulgação"}];
  var L=store(KEY,seed);
  var PR=[["Brigadeiro gourmet (cx 6)",24,9],["Bolo no pote",12,4.5],["Torta de limão (fatia)",9,3.2]];
  function draw(){
    var e=0,s=0,by={};L.forEach(function(x){if(x.v>0)e+=x.v;else s-=x.v;by[x.c]=(by[x.c]||0)+x.v});
    var arr=Object.keys(by).map(function(k){return [k,by[k]]}).sort(function(a,b){return Math.abs(b[1])-Math.abs(a[1])});var mx=Math.max.apply(null,arr.map(function(x){return Math.abs(x[1])}))||1;
    root.innerHTML='<span class="badge">Exemplo interativo</span><h3>Painel do mês (loja fictícia)</h3><p class="small" style="margin-bottom:6px">Adicione uma entrada ou saída e veja o saldo mudar. Os lançamentos ficam guardados neste aparelho.</p>'
     +'<div class="tiles"><div class="tile g"><small>Entradas</small><b>'+money(e)+'</b></div><div class="tile r"><small>Saídas</small><b>'+money(s)+'</b></div><div class="tile"><small>Saldo</small><b style="color:'+(e-s>=0?"var(--good)":"var(--bad)")+'">'+money(e-s)+'</b></div></div>'
     +'<div class="bars">'+arr.map(function(r){return '<div class="b"><div><span>'+esc(r[0])+'</span><b>'+(r[1]>=0?"+":"−")+money(Math.abs(r[1]))+'</b></div><i class="'+(r[1]>=0?"in":"")+'" style="width:'+Math.round(Math.abs(r[1])/mx*100)+'%"></i></div>'}).join("")+'</div>'
     +'<form id="xf" style="margin-top:14px"><div class="f"><label for="xD">Descrição</label><input id="xD" placeholder="Ex.: Venda de domingo" required></div><div class="two"><div class="f"><label for="xV">Valor (R$)</label><input id="xV" type="number" min="1" step="0.01" inputmode="decimal" required></div><div class="f"><label for="xT">Tipo</label><select id="xT"><option value="e">Entrada</option><option value="s">Saída</option></select></div></div><div class="acts"><button class="btn org" type="submit">Lançar</button><button class="btn ghost" type="button" data-a="reset">Voltar ao exemplo</button><button class="btn ghost" type="button" data-a="rel">Relatório do mês</button></div></form>'
     +'<h3 style="margin-top:22px">Lucro por produto</h3><div style="overflow-x:auto"><table><thead><tr><th>Produto</th><th class="r">Preço</th><th class="r">Custo</th><th class="r">Sobra</th></tr></thead><tbody>'+PR.map(function(p){return '<tr><td>'+esc(p[0])+'</td><td class="r">'+money(p[1])+'</td><td class="r">'+money(p[2])+'</td><td class="r"><b>'+money(p[1]-p[2])+'</b><br><span class="small">'+Math.round((p[1]-p[2])/p[1]*100)+'%</span></td></tr>'}).join("")+'</tbody></table></div><p class="note">Custos estimados por unidade, só para o exemplo.</p>'
     +'<div id="rel"></div>';
  }
  root.addEventListener("submit",function(ev){ev.preventDefault();var v=parseFloat($("#xV",root).value);if(!(v>0))return;var ent=$("#xT",root).value==="e";L.push({d:$("#xD",root).value.trim()||"Lançamento",v:ent?v:-v,c:ent?"Outras entradas":"Outras despesas"});save(KEY,L);toast("Lançamento adicionado");draw()});
  root.addEventListener("click",function(ev){var b=ev.target.closest("button[data-a]");if(!b)return;
    if(b.dataset.a==="reset"){L=JSON.parse(JSON.stringify(seed));save(KEY,L);draw()}
    else if(b.dataset.a==="rel"){var e=0,s=0;L.forEach(function(x){if(x.v>0)e+=x.v;else s-=x.v});
      var t="Resumo do mês\nEntradas: "+money(e)+"\nSaídas: "+money(s)+"\nSaldo: "+money(e-s)+"\n\nLançamentos:\n"+L.map(function(x){return (x.v>0?"+ ":"- ")+money(Math.abs(x.v))+"  "+x.d}).join("\n");
      $("#rel",root).innerHTML='<div class="out">'+esc(t)+'</div><div class="acts"><button class="btn sm org" data-a="cp" data-t="'+esc(t)+'">Copiar relatório</button></div>'}
    else if(b.dataset.a==="cp")copy(b.dataset.t)});
  draw();
}

var D={sites:demoSites,apps:demoApps,ia:demoIA,prosp:demoProsp,painel:demoPainel};
document.querySelectorAll("[data-demo]").forEach(function(el){var f=D[el.dataset.demo];if(f)f(el)});

/* PWA */
if("serviceWorker" in navigator&&location.protocol!=="file:"){window.addEventListener("load",function(){try{navigator.serviceWorker.register("sw.js").catch(function(){})}catch(e){}})}
})();
