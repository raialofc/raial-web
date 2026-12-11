import os, json
import qrcode

WHATS = "5511954829424"            # (11) 95482-9424 - confirmar antes de publicar
WHATS_TXT = "(11) 95482-9424"
INSTA = "raial.web"
SITE_NAME = "Raial Web"
AMOSTRA = "https://raialofc.github.io/Studio-amostra/"
MSG = "Olá, Kelvin! Vi o site da Raial Web e gostaria de um orçamento sem compromisso."
from urllib.parse import quote
WA = f"https://wa.me/{WHATS}?text={quote(MSG)}"

PAGES = [
 ("index.html", "Início"),
 ("sites.html", "Sites que vendem"),
 ("apps.html", "Apps que organizam"),
 ("ia.html", "IA que trabalha por você"),
 ("prospeccao.html", "Prospecção"),
 ("painel.html", "Painel financeiro"),
]
SHORT = {"index.html":"Início","sites.html":"Sites","apps.html":"Apps","ia.html":"IA","prospeccao.html":"Prospecção","painel.html":"Painel"}

def head(file, title, desc):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#12081f">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="img/kelvin.jpg">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<header class="top"><div class="wrap">
 <div class="bar">
  <a class="logo" href="index.html" aria-label="Raial Web, início">Raial <b>Web</b></a>
  <nav class="menu" aria-label="Principal">{''.join(f'<a href="{f}"'+(' aria-current="page"' if f==file else '')+f'>{SHORT[f]}</a>' for f,_ in PAGES)}</nav>
  <button class="burger" aria-label="Abrir menu" aria-expanded="false">☰</button>
 </div>
 <nav class="drawer" aria-label="Menu">{''.join(f'<a href="{f}"'+(' aria-current="page"' if f==file else '')+f'>{n}</a>' for f,n in PAGES)}</nav>
</div></header>
<main>
'''

def foot():
    return f'''</main>
<a class="wafab" href="{WA}" aria-label="Chamar no WhatsApp">💬<span class="t"> WhatsApp</span></a>
<footer><div class="wrap">
 <div><div class="logo" style="font-size:30px">Raial <b>Web</b></div><p class="small" style="margin-top:8px">Sites, aplicativos e inteligência artificial para pequenos negócios. Guarulhos/SP.</p><p class="small" style="margin-top:8px">Exemplos e dados mostrados neste site são fictícios.</p></div>
 <div><h4>Conheça</h4>{''.join(f'<a href="{f}">{n}</a>' for f,n in PAGES)}</div>
 <div><h4>Contato</h4><a href="{WA}">WhatsApp: {WHATS_TXT}</a><a href="https://instagram.com/{INSTA}">Instagram: @{INSTA}</a><a href="{AMOSTRA}">Ver app de exemplo</a></div>
</div></footer>
<div class="toast" id="toast" role="status"></div>
<script src="js/app.js"></script>
</body>
</html>
'''

def cta(title="Quer um orçamento sem compromisso?", text="Conte o que o seu negócio precisa. Antes de qualquer pagamento, você vê um modelo do seu projeto."):
    return f'''<section><div class="wrap"><div class="band"><h2>{title}</h2><p style="max-width:52ch;margin-inline:auto">{text}</p><div class="row"><a class="btn org" href="{WA}">Chamar no WhatsApp</a><a class="btn ghost" href="https://instagram.com/{INSTA}">Ver o Instagram</a></div></div></div></section>'''

def pager(file):
    i = [f for f,_ in PAGES].index(file)
    prev = PAGES[i-1] if i>0 else None
    nxt = PAGES[i+1] if i < len(PAGES)-1 else None
    h = '<section style="padding-top:0"><div class="wrap pager">'
    if prev: h += f'<a href="{prev[0]}"><small>← Anterior</small><b>{prev[1]}</b></a>'
    if nxt: h += f'<a href="{nxt[0]}" style="text-align:right"><small>Próxima →</small><b>{nxt[1]}</b></a>'
    return h + '</div></section>'

def hero(tag, h1, lead):
    return f'<section style="padding:44px 0 26px"><div class="wrap"><div class="tag">{tag}</div><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'

def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t,d in items) + '</ol>'

def cards(items, cls="g3"):
    return f'<div class="grid {cls}">' + ''.join(f'<div class="card"><div class="ic">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i,t,d in items) + '</div>'

pages = {}

# ---------------- HOME ----------------
home = head("index.html", "Raial Web | Sites, aplicativos e IA para pequenos negócios",
  "Raial Web: sites, aplicativos e inteligência artificial acessíveis para microempreendedores. Por Kelvin Raial, Guarulhos/SP.")
home += f'''
<section class="hero"><div class="wrap">
 <div>
  <div class="tag">Raial Web · Guarulhos/SP</div>
  <h1>Organizo e simplifico a vida de quem <em>empreende</em></h1>
  <p class="lead">Sites, aplicativos e inteligência artificial para pequenos negócios, com preço e linguagem que cabem no seu bolso.</p>
  <div class="row"><a class="btn org" href="{WA}">Chamar no WhatsApp</a><a class="btn ghost" href="#entrego">Ver o que eu faço</a></div>
  <div class="chips"><span class="chip">Quase 10 anos em logística</span><span class="chip">Graduando em Inteligência Artificial</span><span class="chip o">Lean Six Sigma</span><span class="chip o">Fundamentos de Gestão de Projetos</span></div>
 </div>
 <div class="ph"><img src="img/kelvin.jpg" alt="Kelvin Raial, fundador da Raial Web, em foto preto e branco" width="1000" height="1250"><div class="cap">Fundador<b>Kelvin Raial</b></div></div>
</div></section>

<section class="alt" id="quem"><div class="wrap">
 <div class="tag">Quem está por trás da Raial Web</div>
 <h2>Experiência de operação, aplicada ao seu negócio</h2>
 <p class="mut" style="max-width:62ch">Meu dia a dia é organizar processos, estoque e rotinas para que tudo funcione sem desperdício. É esse olhar que levo para criar sites, aplicativos e ferramentas simples para pequenos negócios.</p>
 <div class="cred grid g2">
  <div class="card"><h3>📦 Quase 10 anos em logística</h3><p>Atuação em operação, conferência e gestão de estoque. Isso me ensinou a enxergar onde o trabalho se perde e como colocar ordem: pedidos, estoque, rotina e controle.</p><p class="small"><b>No seu projeto:</b> apps de pedidos e estoque pensados para a vida real.</p></div>
  <div class="card"><h3>🔁 Lean Six Sigma</h3><p>Certificação em melhoria contínua pela FM2S, com foco em reduzir desperdício e retrabalho e em decidir com base em dados.</p><p class="small"><b>No seu projeto:</b> ferramentas enxutas, sem recurso que ninguém usa.</p></div>
  <div class="card"><h3>🗂️ Fundamentos de Gestão de Projetos</h3><p>Curso concluído pela FM2S sobre como organizar escopo, prazo e entrega.</p><p class="small"><b>No seu projeto:</b> combinados claros desde o começo: o que será feito, em quanto tempo e como.</p></div>
  <div class="card"><h3>🤖 Graduando em Inteligência Artificial</h3><p>Formação em andamento, voltada a dados, programação e modelos de previsão.</p><p class="small"><b>No seu projeto:</b> previsão de vendas e textos prontos, com uso responsável de IA.</p></div>
 </div>
</div></section>

<section id="porque"><div class="wrap why">
 <div><div class="tag">Por que criei a Raial Web</div><p class="quote">Quem tem uma lojinha ou faz um negócio pequeno também merece tecnologia de verdade.</p></div>
 <div>
  <p>A ideia nasceu pensando nos <b>microempreendedores</b>: quem tem uma loja pequena, vende de casa ou está começando, e muitas vezes tem <b>baixa renda</b>.</p>
  <p>Muita gente não consegue pagar aluguel de ponto comercial nem uma estrutura grande. Um site, um link no Instagram ou um aplicativo simples pode ser a vitrine dessa pessoa, com atendimento organizado e sem gastar o que não tem.</p>
  <p>Por isso a Raial Web trabalha com <b>soluções acessíveis</b>: você começa pequeno, vê um modelo antes de pagar e cresce no seu ritmo.</p>
 </div>
</div></section>

<section class="alt" id="entrego"><div class="wrap">
 <div class="tag">O que eu entrego</div><h2>Cinco frentes para o seu negócio</h2>
 <div class="grid g3">
  <a class="card" href="sites.html"><div class="ic">🌐</div><h3>Sites que vendem</h3><p>Cardápio, link único, página de agendamento e QR code.</p><span class="go">Ver detalhes →</span></a>
  <a class="card" href="apps.html"><div class="ic">📱</div><h3>Apps que organizam</h3><p>Pedidos, clientes e estoque, instalável no celular.</p><span class="go">Ver detalhes →</span></a>
  <a class="card" href="ia.html"><div class="ic">✨</div><h3>IA que trabalha por você</h3><p>Previsão de vendas e textos prontos.</p><span class="go">Ver detalhes →</span></a>
  <a class="card" href="prospeccao.html"><div class="ic">🎯</div><h3>Prospecção</h3><p>Captar contatos e lembrar a hora de chamar o cliente.</p><span class="go">Ver detalhes →</span></a>
  <a class="card" href="painel.html"><div class="ic">💰</div><h3>Painel financeiro</h3><p>Entradas, saídas, saldo e lucro por produto.</p><span class="go">Ver detalhes →</span></a>
  <div class="card" style="border-style:dashed"><div class="ic">🧩</div><h3>Sob medida</h3><p>Não achou o que precisa? Conte o seu caso e vemos juntos o que cabe.</p></div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="tag">Como eu trabalho</div><h2>Do primeiro contato à entrega</h2>
 {steps([("Conversa sem compromisso","Você conta como o negócio funciona hoje e o que mais atrapalha."),("Você vê um modelo","Antes de pagar, mostro como ficaria o seu projeto."),("Ajustes e combinados","Definimos o que será feito, o prazo e o valor, por escrito."),("Entrega e acompanhamento","Você recebe pronto para usar e eu explico como mexer.")])}
 <p class="note">Valores acessíveis e combinados por escrito. Não prometo resultado de vendas: entrego ferramentas para o seu negócio ficar mais organizado e mais visível.</p>
</div></section>
''' + cta() + foot()
pages["index.html"] = home

# ---------------- SITES ----------------
p = head("sites.html","Sites que vendem | Raial Web","Cardápio, link único, página de agendamento e QR code para pequenos negócios. Veja como funciona, as ferramentas e um exemplo.")
p += hero("Sites", "Sites que <em>vendem</em>", "Presença profissional na internet, sem precisar de loja física.")
p += f'''
<section class="alt"><div class="wrap">
 <div class="tag">O que é</div><h2>Uma vitrine que fica aberta o dia todo</h2>
 <p class="mut" style="max-width:62ch">Um site é a página do seu negócio na internet: mostra o que você vende, quanto custa e como falar com você. O cliente entra pelo celular, escolhe e já chama no WhatsApp. É especialmente útil para quem não tem ponto comercial.</p>
 {cards([("🍰","Site com cardápio ou catálogo","Produtos, fotos e preços, com pedido direto pelo WhatsApp."),("🔗","Link único para a bio","WhatsApp, Instagram, endereço e cardápio em um só link."),("🏢","Site institucional","Quem somos, serviços, contato e localização no mapa."),("📅","Página de agendamento","O cliente escolhe o serviço e chama você para confirmar."),("📲","QR code do negócio","Para balcão, embalagem e cartão, levando ao seu site.")])}
</div></section>

<section><div class="wrap">
 <div class="tag">Como funciona</div><h2>Do pedido do cliente até você</h2>
 {steps([("O cliente chega","Pelo link na bio do Instagram, por um QR code ou pesquisando no Google."),("Escolhe no celular","Vê produtos, preços e fotos e monta o pedido."),("O pedido vai para o seu WhatsApp","A mensagem já chega pronta, com itens e total."),("Você confirma e entrega","A conversa e o pagamento continuam do jeito que você já usa.")])}
</div></section>

<section class="alt"><div class="wrap">
 <div class="tag">Ferramentas</div><h2>O que pode ser usado</h2>
 <p class="mut" style="max-width:62ch">Escolho as ferramentas pelo que cabe no seu orçamento. Muitas são gratuitas ou de custo baixo.</p>
 <div class="grid g3" style="margin-top:18px">
  <div class="card"><h3>WhatsApp</h3><p>Botão de pedido com mensagem pronta. Seu cliente já está lá.</p></div>
  <div class="card"><h3>Instagram</h3><p>Link na bio levando ao cardápio ou à agenda.</p></div>
  <div class="card"><h3>Google Meu Negócio e Mapa</h3><p>Para o cliente achar você na busca e saber onde fica.</p></div>
  <div class="card"><h3>QR code</h3><p>Em embalagem, balcão ou cartão, abrindo o site na hora.</p></div>
  <div class="card"><h3>Domínio e hospedagem</h3><p>O endereço do site (como seunegocio.com.br) e o lugar onde ele fica. Você decide o que contratar, no seu nome.</p></div>
  <div class="card"><h3>Fotos e identidade</h3><p>Uso as suas fotos e cores. Quando não houver, ajudo a organizar o essencial.</p></div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="tag">Exemplo</div><h2>Experimente um cardápio com pedido</h2>
 <div class="demo" data-demo="sites"></div>
 <p class="note">Exemplo com loja fictícia. Para ver um site completo no estilo de um estúdio de beleza, abra o <a href="{AMOSTRA}#site" style="color:var(--org);font-weight:800">app de exemplo, aba Site</a>.</p>
</div></section>
''' + cta() + pager("sites.html") + foot()
pages["sites.html"] = p

# ---------------- APPS ----------------
p = head("apps.html","Apps que organizam | Raial Web","Aplicativos para pedidos, clientes e estoque que funcionam no celular, instalam como app e abrem até sem internet.")
p += hero("Aplicativos", "Apps que <em>organizam</em>", "Funcionam no celular, sem complicação e sem mensalidade de sistema pesado.")
p += f'''
<section class="alt"><div class="wrap">
 <div class="tag">O que é</div><h2>Um aplicativo do tamanho do seu negócio</h2>
 <p class="mut" style="max-width:62ch">Aplicativo é um programa no celular. Os meus são feitos para tarefas do dia a dia: anotar pedidos, guardar contatos de clientes e controlar o estoque. Nada de tela confusa.</p>
 {cards([("🧾","Controle de pedidos","Quem pediu, o que, para quando e se já pagou."),("👥","Cadastro de clientes","Contatos, histórico de compras e aniversários."),("📦","Controle de estoque","Entradas, saídas e aviso de produto acabando."),("🛒","Catálogo com carrinho","O cliente monta o pedido e envia pronto pelo WhatsApp."),("📱","App instalável (PWA)","Abre como aplicativo e funciona até sem internet.")])}
</div></section>

<section><div class="wrap">
 <div class="tag">Como a mecânica funciona</div><h2>Instala como app, guarda os dados no aparelho</h2>
 {steps([("Você abre o link no celular","Não precisa de loja de aplicativos. Pelo navegador, aparece a opção de instalar."),("O ícone vai para a tela inicial","Abre em tela cheia, como qualquer outro app."),("Os dados ficam no seu aparelho","Pedidos, clientes e estoque são guardados no celular. Dá para usar sem internet."),("Se precisar, evolui depois","Quando o negócio crescer, o app pode ganhar sincronização entre aparelhos e backup.")])}
 <p class="note">Ponto de atenção: nesse formato simples, os dados ficam só naquele celular. Se o aparelho for trocado ou perdido, é preciso ter cópia de segurança. Combino isso com você antes de começar.</p>
</div></section>

<section class="alt"><div class="wrap">
 <div class="tag">Exemplos</div><h2>Veja funcionando</h2>
 <div class="grid g2">
  <div class="demo" data-demo="apps"></div>
  <div class="demo"><span class="badge">App completo de exemplo</span><h3>Studio Exemplo</h3><p class="small" style="margin:8px 0 12px">Um app inteiro para estúdio de unhas e cílios, com dados fictícios: agenda, clientes, caixa, IA, divulgação e a página que a cliente vê. Dá para instalar no celular.</p><a class="btn org" href="{AMOSTRA}">Abrir o app de exemplo</a><div class="chips"><span class="chip">Agenda</span><span class="chip">Clientes</span><span class="chip">Caixa</span><span class="chip">IA</span><span class="chip">Site</span></div></div>
 </div>
</div></section>
''' + cta() + pager("apps.html") + foot()
pages["apps.html"] = p

# ---------------- IA ----------------
p = head("ia.html","IA que trabalha por você | Raial Web","Inteligência artificial para pequenos negócios: previsão de vendas, textos prontos, atendimento rápido e ideias de promoção.")
p += hero("Inteligência artificial", "IA que <em>trabalha</em> por você", "Preditiva e generativa: ajuda a prever o que vem e a escrever o que você precisa.")
p += f'''
<section class="alt"><div class="wrap">
 <div class="tag">O que a IA faz</div><h2>Duas tarefas que poupam seu tempo</h2>
 <div class="grid g2">
  <div class="card"><div class="ic">📈</div><h3>IA preditiva: olha o passado para estimar o futuro</h3><p>Analisa o histórico de vendas e estima as próximas semanas. Ajuda a decidir quanto produzir, comprar e quando fazer promoção.</p></div>
  <div class="card"><div class="ic">✍️</div><h3>IA generativa: escreve para você</h3><p>Cria legendas, descrições de produto e respostas de WhatsApp a partir dos seus produtos e preços. Você revisa e publica.</p></div>
 </div>
 {cards([("📈","Previsão de vendas","Estima as próximas semanas a partir do seu histórico."),("✍️","Textos prontos","Legendas, descrições e respostas de WhatsApp."),("💬","Atendimento rápido","Respostas sugeridas para as perguntas mais comuns."),("🎯","Ideias de promoção","Sugestões com base no que mais vende.")],"g2")}
</div></section>

<section><div class="wrap">
 <div class="tag">Como funciona</div><h2>Em quatro passos</h2>
 {steps([("Reúno os seus dados","Vendas por semana, produtos e preços. Quanto mais histórico real, melhor."),("O modelo encontra o padrão","Por exemplo, se as vendas estão subindo, estáveis ou caindo."),("Você recebe uma estimativa com margem","Uma faixa, e não um número único: ela mostra a incerteza."),("Você decide","A IA sugere, você revisa. A decisão final é sempre sua.")])}
 <p class="note"><b>Limites:</b> previsão é estimativa, não garantia, e depende de ter histórico. Textos gerados por IA precisam de revisão antes de publicar.</p>
</div></section>

<section class="alt"><div class="wrap">
 <div class="tag">Exemplos</div><h2>Veja a IA em ação</h2>
 <div data-demo="ia"></div>
 <p class="note">Neste site, a previsão é calculada de verdade, pela tendência das semanas mostradas. Os textos vêm de modelos prontos, para você ver o formato. No projeto real, uma IA escreve a partir dos seus dados.</p>
</div></section>
''' + cta() + pager("ia.html") + foot()
pages["ia.html"] = p

# ---------------- PROSPECÇÃO ----------------
qr = "img/qr-whatsapp.png"
p = head("prospeccao.html","Prospecção | Raial Web","Ferramentas para atrair e manter clientes: captação de contatos, lista de leads, lembretes de retorno, avaliações e campanhas.")
p += hero("Prospecção", "Mais <em>clientes</em>", "Ferramentas para atrair e manter clientes, do jeito certo e com autorização.")
p += f'''
<section class="alt"><div class="wrap">
 <div class="tag">O que é</div><h2>Atrair, organizar e voltar a falar com o cliente</h2>
 <p class="mut" style="max-width:62ch">Prospectar é buscar novos clientes e não perder os que já compraram. Muitas vendas se perdem por esquecimento: alguém pediu preço e ninguém respondeu, ou um cliente sumiu e ninguém lembrou de chamar.</p>
 {cards([("📝","Captação de contatos","Formulário ou QR code que reúne nome e WhatsApp de quem tem interesse."),("📋","Lista de clientes e leads","Quem pediu orçamento, quem comprou e quem sumiu, tudo organizado."),("⏰","Lembretes de retorno","Aviso para chamar o cliente na hora certa."),("⭐","Avaliações e indicações","QR code para pedir avaliação e cupom para quem indicar um amigo."),("🤖","Campanhas com IA","Textos de promoção prontos para enviar a quem autorizou receber.")])}
</div></section>

<section><div class="wrap">
 <div class="tag">Como funciona</div><h2>Do primeiro interesse ao cliente que volta</h2>
 {steps([("A pessoa deixa o contato","Pelo link da bio, QR code ou formulário, autorizando receber mensagens."),("O contato entra na sua lista","Com o interesse e o status: novo, respondido ou virou cliente."),("Você responde e acompanha","A lista mostra quem ainda não foi atendido."),("O sistema lembra de chamar","Conforme o ritmo de cada cliente, avisa quando é hora de falar de novo."),("Você pede avaliação e indicação","Depois do atendimento, com mensagem e QR code prontos.")])}
 <p class="note"><b>Regras que sigo:</b> envio apenas a contatos que autorizaram ou que já são clientes, com opção de sair da lista. Não faço disparo em massa e não prometo resultado de vendas.</p>
</div></section>

<section class="alt"><div class="wrap">
 <div class="tag">Exemplos</div><h2>Experimente</h2>
 <div class="grid g2" style="align-items:start">
  <div class="demo" data-demo="prosp"></div>
  <div class="demo"><span class="badge">Exemplo de QR code</span><h3>Escaneie e fale comigo</h3><p class="small" style="margin:8px 0 14px">Este QR abre o meu WhatsApp. Um QR assim, do seu negócio, pode ir no balcão, na embalagem ou no cartão e levar para o seu site, cardápio ou avaliação.</p><div class="qr"><img src="{qr}" alt="QR code que abre o WhatsApp da Raial Web" width="150" height="150"></div></div>
 </div>
</div></section>
''' + cta() + pager("prospeccao.html") + foot()
pages["prospeccao.html"] = p

# ---------------- PAINEL ----------------
p = head("painel.html","Painel financeiro | Raial Web","Painel financeiro simples para MEI e autônomos: entradas, saídas, saldo, gráficos do mês e lucro por produto.")
p += hero("Gestão", "Painel <em>financeiro</em>", "Entradas, saídas e saldo em um só lugar, no lugar do caderno.")
p += f'''
<section class="alt"><div class="wrap">
 <div class="tag">Para que serve</div><h2>Saber quanto entra, quanto sai e quanto sobra</h2>
 <p class="mut" style="max-width:62ch">Muito pequeno negócio mistura o dinheiro da casa com o da venda e só descobre o resultado no fim do mês, se descobrir. O painel mostra isso de forma simples, para você decidir com números e não com palpite. Ideal para MEI e autônomos que ainda controlam tudo no caderno.</p>
 {cards([("💰","Entradas e saídas","Registro simples das vendas e das despesas."),("📊","Gráficos do mês","Veja para onde o dinheiro vai e o que mais rende."),("🧮","Lucro por produto","Descubra quanto sobra em cada item que você vende."),("📤","Relatório pronto","Resumo do mês para consultar ou mandar ao contador.")],"g2")}
</div></section>

<section><div class="wrap">
 <div class="tag">Como funciona</div><h2>Três toques para registrar</h2>
 {steps([("Você lança a venda ou a despesa","Descrição, valor e se entrou ou saiu."),("O painel soma e organiza","Saldo do mês e comparação por categoria."),("Você enxerga o que importa","Quais produtos sobram mais, onde o dinheiro está indo."),("Gera o resumo do mês","Pronto para consultar, guardar ou enviar ao contador.")])}
 <p class="note">O painel ajuda no controle, mas não substitui um contador: impostos e notas fiscais devem ser tratados com um profissional.</p>
</div></section>

<section class="alt"><div class="wrap">
 <div class="tag">Exemplo</div><h2>Mexa nos números</h2>
 <div class="demo" data-demo="painel"></div>
 <p class="note">Valores fictícios. Os lançamentos que você adicionar ficam apenas neste aparelho.</p>
</div></section>
''' + cta("Vamos organizar o seu dinheiro?", "Conte como você controla hoje. Monto um modelo do painel para o seu negócio antes de qualquer pagamento.") + pager("painel.html") + foot()
pages["painel.html"] = p

for f, h in pages.items():
    open(f, "w", encoding="utf-8").write(h)

# QR do WhatsApp (gerado aqui para garantir que aponta para o número configurado)
img = qrcode.QRCode(box_size=14, border=2, error_correction=qrcode.constants.ERROR_CORRECT_M)
img.add_data(f"https://wa.me/{WHATS}"); img.make(fit=True)
img.make_image(fill_color="#2e1065", back_color="white").save("img/qr-whatsapp.png")

json.dump({
 "name":"Raial Web","short_name":"Raial Web","description":"Sites, aplicativos e IA para pequenos negócios.",
 "start_url":"./","scope":"./","display":"standalone","orientation":"portrait","lang":"pt-BR",
 "background_color":"#12081f","theme_color":"#12081f",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"icons/icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]
}, open("manifest.webmanifest","w",encoding="utf-8"), ensure_ascii=False, indent=1)

assets = ["./"] + [f for f,_ in PAGES] + ["css/style.css","js/app.js","img/kelvin.jpg","img/qr-whatsapp.png","fonts/permanent-marker.woff2","manifest.webmanifest","icons/icon-192.png","icons/icon-512.png"]
open("sw.js","w").write('''/* Rede primeiro, cache como reserva: atualiza sozinho e abre sem internet. */
var CACHE="raial-web-v1";
var ASSETS=%s;
self.addEventListener("install",function(e){e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(ASSETS)}).then(function(){return self.skipWaiting()}))});
self.addEventListener("activate",function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k!==CACHE}).map(function(k){return caches.delete(k)}))}).then(function(){return self.clients.claim()}))});
self.addEventListener("fetch",function(e){var r=e.request;if(r.method!=="GET")return;
 e.respondWith(fetch(r).then(function(res){if(res&&res.ok&&(new URL(r.url).origin===location.origin||/fonts\\.(googleapis|gstatic)\\.com/.test(r.url))){var cp=res.clone();caches.open(CACHE).then(function(c){c.put(r,cp)})}return res}).catch(function(){return caches.match(r).then(function(m){return m||caches.match("index.html")})}))});
''' % json.dumps(assets))
print("ok", list(pages))
