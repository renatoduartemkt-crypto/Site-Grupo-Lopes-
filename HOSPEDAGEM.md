# Site Grupo Lopes: guia de transferência para o domínio definitivo

Para quem vai hospedar o site (TI, agência ou provedor). Leia antes de subir os arquivos.

## 1. O que é este site

- **Site estático:** 1 página principal (`index.html`) mais a página de privacidade (`privacidade.html`), 1 arquivo de estilo (`styles.css`), 1 script (`script.js`) e a pasta `assets/` com imagens e fontes.
- **Não precisa de** banco de dados, PHP, WordPress, Node ou instalação.
- **Não depende de nenhum serviço externo para funcionar:** fontes, imagens e animações estão todas dentro do pacote (sem CDN, sem Google Fonts).
- **Todos os caminhos são relativos.** O site funciona na raiz do domínio (`grupolopes.com.br/`) ou numa subpasta (`dominio.com.br/grupo/`), sem editar nada.

## 2. Conteúdo do pacote

```
pacote-site-grupo-lopes-AAAA-MM-DD/
├── site/                     ← SUBIR O CONTEÚDO DESTA PASTA
│   ├── index.html
│   ├── privacidade.html
│   ├── styles.css
│   ├── script.js
│   ├── .htaccess             (configuração Apache; arquivo oculto, não esquecer)
│   ├── robots.txt
│   └── assets/               (imagens, logos e fontes)
├── LEIA-ME-HOSPEDAGEM.md     (este guia, NÃO subir)
├── MANIFESTO.txt             (lista de todos os arquivos com tamanho, para conferência)
└── verificar_site.py         (conferência automática de links e imagens, NÃO subir)
```

## 3. Como publicar

1. Copie **o conteúdo** da pasta `site/` para a pasta pública do domínio (`public_html`, `www`, `htdocs` ou equivalente). `index.html` deve ficar direto na pasta pública, não dentro de uma subpasta `site/`.
2. Mantenha a pasta `assets/` com esse nome e todos os arquivos dentro dela.
3. **Não renomeie nenhum arquivo.** Servidores Linux diferenciam maiúsculas de minúsculas: `GRUPO_LOPES-branca.png` ≠ `grupo_lopes-branca.png`.
4. Por FTP, use **modo binário** (ou automático). Em modo texto (ASCII), imagens e fontes chegam corrompidas.
5. Garanta que o `.htaccess` foi enviado. Alguns programas de FTP escondem arquivos que começam com ponto.
6. Confira a quantidade: o total de arquivos enviados deve bater com o `MANIFESTO.txt`.

### Servidores que não são Apache

O `.htaccess` só vale para Apache (cPanel, Hostgator, Locaweb, KingHost e similares). Em Nginx ou IIS ele é ignorado sem causar erro. Nesses casos, peça ao administrador para garantir:

- `index.html` como página inicial;
- os tipos `image/webp` para `.webp` e `font/ttf` para `.ttf`;
- codificação UTF-8 (sem ela, os acentos aparecem quebrados).

Se o `.htaccess` causar **erro 500** em algum provedor, apague as linhas que o provedor não aceita ou remova o arquivo inteiro. O site funciona sem ele; ele só melhora cache e compatibilidade.

## 4. Conferência depois de publicar (5 minutos)

Abra o site no domínio novo, no computador e no celular, e confira:

| # | O que conferir | Como deve estar |
|---|---|---|
| 1 | Primeira tela | Mosaico de logos em blocos brancos: 6 empresas em 2 fileiras de 3 e o Grupo numa faixa no meio, com filete na cor de cada marca; logos flutuando de leve (sem girar); faixa azul-marinho com 30+ / 6 / 13 |
| 2 | Fontes | Textos na fonte Azo Sans (arredondada), não em Arial/Times |
| 3 | Menu | Links do topo levam a cada seção; no celular, cabeçalho baixo com botão "Menu" que abre e fecha a lista |
| 4 | Nossa história | Fundo branco; 12 marcos em 2 faixas (1995–2014 e 2020–2025); ao rolar até a seção, a linha se desenha e os marcos aparecem um a um; no celular, linha vertical |
| 5 | Nossas marcas | Ao rolar, os 6 cards trocam (01/06 a 06/06); as bolinhas no alto levam direto a cada empresa e "Pular para Onde estamos" salta a sequência; com a tecla Tab, a sequência acompanha o foco |
| 6 | Fotos dos 6 cards | Cada empresa com uma animação própria: Lopes (mosaico do folder), DFS (linhas de planta), A2J (mosaico laranja e azul com fotos de ferramentas Stanley; 5 blocos trocam de foto de tempos em tempos), Opta (rede de conexões), TriAL (varredura digital), Lupus (gráfico dourado subindo). Na Lopes, faixa de 14 logos deslizando |
| 7 | Cards da A2J e da Opta | Logos de marcas abaixo do texto (4 e 8) |
| 8 | Mapa | Ao clicar num estado, aparecem as empresas que atuam nele |
| 9 | Contato | E-mail abre o programa de e-mail; telefone liga no celular |
| 10 | Botões "Visitar o site" | Pílula na cor de cada empresa, com seta num círculo; abre o site correto em nova aba |
| 11 | Privacidade | Link "Política de privacidade" no rodapé abre a página e o "Voltar ao site" retorna |
| 12 | Cadeado | Endereço abre com `https://` e cadeado, sem aviso de segurança |

Conferência automática, antes de subir (precisa de Python 3):

```
python verificar_site.py site
```

A resposta deve terminar com `OK: nenhum link interno quebrado...`.

## 5. Ajustes que dependem do domínio final

Faça depois que o endereço definitivo estiver no ar. Troque `https://DOMINIO-FINAL` pelo endereço real, sem barra no fim.

**a) HTTPS e endereço único.** Ative o certificado SSL (Let's Encrypt costuma ser gratuito no provedor) e escolha uma versão principal, com ou sem `www`. A outra deve redirecionar para ela.

**b) Prévia ao compartilhar no WhatsApp, LinkedIn e afins.** Cole dentro do `<head>` do `index.html`, logo abaixo da linha `<meta name="description" ...>`:

```html
<link rel="canonical" href="https://DOMINIO-FINAL/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Grupo Lopes">
<meta property="og:title" content="Grupo Lopes — Negócios que se complementam">
<meta property="og:description" content="Desde 1995, o Grupo Lopes conecta negócios, pessoas e oportunidades em distribuição, suprimentos, tecnologia, representação, investimentos e soluções financeiras.">
<meta property="og:url" content="https://DOMINIO-FINAL/">
<meta property="og:image" content="https://DOMINIO-FINAL/assets/lopes-mosaico-b.webp">
<meta name="twitter:card" content="summary_large_image">
```

**c) Mapa do site para o Google.** Crie `sitemap.xml` na pasta pública:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://DOMINIO-FINAL/</loc></url>
</urlset>
```

Depois, troque o `robots.txt` por:

```
User-agent: *
Allow: /
Sitemap: https://DOMINIO-FINAL/sitemap.xml
```

**d) Google Search Console.** Cadastre o domínio e envie o `sitemap.xml`.

**e) Endereço provisório.** O site também está em `https://renatoduartemkt-crypto.github.io/Site-Grupo-Lopes-/` (GitHub Pages). Quando o definitivo estiver no ar, desative o GitHub Pages do repositório. Assim o Google não indexa duas cópias do site.

## 6. Dados que aparecem no site (para conferência)

- E-mail: contato@distribuidoralopes.com.br
- Telefone: (67) 3378-2000
- Endereço: Av. João B. Fernandes, 1415, Polo Empresarial, Campo Grande/MS, CEP 79108-630
- Rodapé: Distribuidora Lopes Comércio Atacadista Ltda., CNPJ 03.456.937/0001-64

Links externos usados:

| Destino | Endereço |
|---|---|
| Distribuidora Lopes | https://www.distribuidoralopes.com.br/ |
| A2J Representações | https://lp.a2jlopes.com.br/ |
| OPTA Suprimentos | https://www.optasuprimentos.com.br/ |
| TriAL | https://www.trialsmart.com.br/ |
| Lupus | https://www.lupusfidc.com.br/ |
| Vagas (Trabalhe conosco) | https://rh.distribuidoralopes.com.br/vagas |
| LinkedIn | https://br.linkedin.com/company/distribuidoralopes |
| Instagram | https://www.instagram.com/distribuidoralopes/ |

A DFS não tem link, por decisão da diretoria.

## 7. Atualizações futuras

O original editável fica no repositório GitHub `renatoduartemkt-crypto/Site-Grupo-Lopes-`. Para atualizar:

1. Edite os arquivos no repositório.
2. Rode `python tools/verificar_site.py` (deve dar OK).
3. Rode `python tools/empacotar.py`. Ele gera um pacote novo com data em `03_Entrega/`.
4. Suba para o servidor só os arquivos que mudaram, ou o pacote inteiro.

Se o domínio final recebeu os ajustes da seção 5, repita esses ajustes no `index.html` do repositório. Assim eles não se perdem na próxima atualização.
