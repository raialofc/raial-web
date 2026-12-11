# Raial Web (site)

Site estático (HTML, CSS e JS), sem servidor. Páginas: Início, Sites, Apps, IA, Prospecção e Painel financeiro.

## Publicar no GitHub Pages
1. Crie um repositório e envie o conteúdo desta pasta (a raiz do repositório deve ter o index.html).
2. Settings > Pages > Deploy from a branch > main > / (root).

## Mudar o telefone ou os textos
Edite as constantes no topo do build.py (WHATS, WHATS_TXT, INSTA, AMOSTRA) e rode `python3 build.py`
(precisa de `pip install qrcode[pil]`). Isso refaz as páginas, o QR code do WhatsApp e o cache offline.

Os exemplos usam dados fictícios. As fotos e dados de terceiros não fazem parte deste site.
