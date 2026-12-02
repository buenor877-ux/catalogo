# 🛍️ Catálogo Bueno Tec

Catálogo online da **Bueno Tec**, um negócio real de venda de artigos eletrônicos e gerais. O cliente navega pelos produtos, monta o pedido e envia direto pelo WhatsApp.

🔗 **Ver online:** https://buenor877-ux.github.io/catalogo/

![Catálogo Bueno Tec](og.jpg)

## O que o site faz

- **505 produtos em 12 categorias**, cada um com foto, descrição e ficha técnica
- **Busca** por nome e **filtro** por categoria
- **8 formas de ordenar:** destaques, preço, nome, novidades, mais vendidos e categoria
- **Paginação**, carregando 24 produtos por vez
- **Pedido pelo WhatsApp:** o cliente escolhe os itens e as quantidades, e o site monta a mensagem pronta
- **Favoritos e pedido salvos** no navegador (`localStorage`), sem precisar de cadastro
- **Link direto para cada produto**, com botão de compartilhar no celular
- **Cartão de pré-visualização** (Open Graph) quando o link é enviado no WhatsApp ou nas redes sociais

## Tecnologias

- HTML, CSS e JavaScript puro, sem framework
- Hospedado no **GitHub Pages**, sem servidor nem banco de dados
- Os dados dos produtos (`produtos.js`) são gerados por um **script em Python** que fica fora deste repositório, porque usa informações internas de custo

## Estrutura

```
index.html    página, estilos e toda a lógica do site
produtos.js   lista de produtos (gerada pelo script Python)
feed.csv      feed dos produtos para a Meta e o Google Merchant Center
gera_feed.py  script Python que recria o feed.csv a partir do produtos.js
img/          fotos dos produtos
og.jpg        imagem do cartão de pré-visualização
logo.png      logotipo
```

## Como rodar localmente

Não precisa instalar nada: basta abrir o `index.html` no navegador.