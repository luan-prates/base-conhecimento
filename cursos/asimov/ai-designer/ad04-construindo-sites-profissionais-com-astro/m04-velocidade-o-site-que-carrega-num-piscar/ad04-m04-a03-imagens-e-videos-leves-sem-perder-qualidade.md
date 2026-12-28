---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Velocidade: o site que carrega num piscar"
aula: 3
titulo: "Imagens e videos leves sem perder qualidade"
duracao: "07:22"
status: transcrita
conteudo_id: 77996
video_id: "1a656608-7818-491c-8508-d15312c856c6"
temas: []
---

# Imagens e videos leves sem perder qualidade

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Velocidade: o site que carrega num piscar](ad04-m04-velocidade-o-site-que-carrega-num-piscar.md)

← [Corrigindo a responsividade do site](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a02-corrigindo-a-responsividade-do-site.md) · [Transições suaves e carregamento inteligente](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a04-transicoes-suaves-e-carregamento-inteligente.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Uma imagem pode transformar completamente um site, mas ela também pode ser o arquivo mais pesado dele. E muita gente tenta resolver isso em dois extremos. Ou deixa a imagem gigantesca mesmo, ou fica comprimindo ela até ela perder a qualidade. E a gente não precisa escolher entre um site ser bonito ou ele ser rápido. Nessa aula, a gente vai otimizar as imagens e os vídeos do nosso site com intenção. E utilizar todos os recursos que o Astro nos fornece, justamente para melhorar esse tipo de coisa. O primeiro passo é conferir as dimensões. Se uma imagem aparece com mil pixels na tela, não faz sentido a gente armazenar ela com 5 mil pixels. Porque o navegador vai mostrar menor, ele vai mostrar somente o espaço que aquela imagem precisa. Mas ele vai baixar aquela imagem de 5 mil pixels, o que vai tornar o teu site mais pesado.

**[00:47]** Então, essa é a imagem que a gente está utilizando ali no nosso site. E se a gente vier aqui em Obter Informações, a gente vai ver que essa nossa imagem é de 1024x1024. Só que aqui, ela só mostra 415 pixels. Então, aqui a gente pode diminuir um pouco a proporção dessa imagem. Basta a gente pegar aquela imagem e jogar aqui para esse site escoche. Joga a imagem aqui e automaticamente a gente vai conseguir modificar ela. Aqui, a gente vai dar um resize nela. Aqui está 1024x1024. Mas a gente não precisa carregar esses 1024. Então, vamos colocar com uma margem de segurança, vamos colocar 750 pixels por 750 pixels. A segunda coisa que a gente vai fazer é uma compressão leve. Então, tu não vai jogar isso aqui lá para o 6, porque olha como fica a qualidade da imagem. Fica muito ruim.

**[01:32]** Então, a gente vai colocar para ficar em uns 75, 80, já fica bom. Então, aqui a gente perde um pouco de qualidade, mas não é tanto a ponto de ser perceptível em um quadradinho menor. Eu vou até deixar em 85%, porque aqui vocês vão ver uma grande diferença. Antes, esse nosso arquivo pesava 658kb. Depois, se a compressão e diminuir o tamanho dela, o nosso arquivo ficou com 52kb, ou seja, 92% mais leve do que antes. Então, vamos baixar essa imagem. A segunda coisa que vocês têm que saber é o formato ideal para carregar a imagem em um site. Geralmente, os melhores formatos são WebP para esse caso. Então, a gente vai pesquisar um jpg to WebP, pode ser o primeiro site.

**[02:17]** E aqui, a gente vai jogar o nosso arquivo da caneta. Converte. E agora, clique em Download. Basta jogar essa imagem aqui dentro do nosso projeto. E aqui eu quero mostrar para vocês as duas diferenças. Essa era a imagem de antes e essa é a nossa imagem agora. Eu vou abri-la lado a lado. A imagem do lado direito é a nossa imagem antiga e a do lado esquerdo é a nossa imagem nova. Sim, a qualidade mudou um pouco, mas como a gente não precisa carregar uma imagem de 1000 pixels naquele pequeno bloco, a gente nem vai ver a diferença. E é muito importante fazer isso com todas as imagens do site para garantir que o site fique cada vez mais leve. E agora, aqui no código, já que a gente já tem a nossa nova imagem WebP, eu vou mostrar para vocês outra função que o Astro tem para deixar o site ainda mais rápido carregando imagens.

**[03:03]** Então, aqui no chat, eu vou pedir para ele substituir essa imagem. Substitua essa imagem por essa. Então, com esse prompt, eu estou substituindo a imagem antiga pela imagem nova. Mas ainda tem mais uma funcionalidade do Astro que vai melhorar ainda mais a performance do site. E o prompt que você vai ter que jogar vai ser exatamente esse. Eu vou deixar ali no material da aula, mas vai ser o seguinte. Substitua as tags img nativas pelo componente image do astro.js image ou astro.assets, importando a foto do source assets. Esse prompt vai fazer a Inteligência Artificial utilizar o que o Astro tem de melhor para otimizar as imagens dentro do site. Pronto, a Inteligência Artificial já alterou em todas as ocorrências onde a gente tinha algum tipo de imagem e já passou a utilizar a forma nativa do Astro para otimizar cada vez mais o carregamento dessas imagens.

**[03:56]** Agora, um outro prompt que eu vou deixar aqui no material também, é muito útil para fazer o site carregar logo na primeira dobra, que vai ser ajuste as imagens principais da primeira dobra para ter o loading eager e fetch priority height. O que você está falando? Esse prompt está dizendo que as imagens que estão na primeira dobra precisam ser carregadas antes do que as outras. Vamos jogar ali para a IA fazer. E com esse prompt, você garante que logo quando a pessoa abrir o seu site, ela já vai ver o conteúdo. Pronto, a IA já mudou isso aqui para a gente. E se a gente vier aqui no nosso site e carregar, a gente vai ver que as imagens de fato estão carregando um pouco mais rápido. E aqui que foi onde a gente fez uma imagem com um pouco de compressão e diminuímos um pouco a resolução dela, nem dá para ver a diferença comparado com as outras canetas.

**[04:41]** Claro que se fosse uma imagem que precisa ter os 1000 pixels para ser renderizada, não faz sentido reduzir ela para 500 pixels, porque aí sim essa redução vai ser perceptível. Agora, se uma imagem precisa de 500 pixels para ser reproduzida, não faz sentido a gente guardar ela em 2000 pixels, porque esses 2000 pixels só está fazendo o site ficar mais pesado. E aqui a gente também já pode ver que a tela inicial carrega mais rápido. Claro que talvez a olho nu, isso não faça tanta diferença aqui para a gente agora, porque a gente está em um ambiente mais controlado. Mas depois, quando a gente jogar o nosso site lá no PageSpeed Insights, na nossa última aula, a gente vai ver que fez diferença. Uma outra coisa que a gente tem que tomar muito cuidado também é na renderização dos vídeos no nosso site, porque os vídeos também são algo muito pesados, muitas vezes mais pesados até do que as fotos.

**[05:27]** E a gente tem um vídeo no nosso site, que é esse aqui. Esse vídeo aqui embaixo pode ser que esteja pesando alguma coisa no nosso site, e é isso que a gente vai corrigir agora também. E o site que eu vou utilizar para diminuir o tamanho do arquivo do vídeo vai ser o ffmpeg-web-cli. Basta a gente entrar aqui, escolher o nosso vídeo, clicar em Compress, e aqui a gente pode ver que o nosso arquivo já fica 43% menor. Antes disso, ele pesava 3.6 MB, mas clicando no Compress e comprimindo ele um pouco, a gente vai ver que ele fica menor, mais leve, e o nosso site agradece. Se a gente quiser, a gente pode comprimir ainda mais, mas lembrando, quanto mais você comprimir, pior a qualidade vai ficar. O nosso intuito aqui não é piorar ao extremo as imagens e os vídeos, só para garantir que o site fique mais rápido, porque é como eu disse no início dessa aula, a gente tem que equilibrar os dois, tanto o site bonito quanto o site rápido.

**[06:18]** Então, eu vou deixar até em 29 aqui, que ele já vai ficar 49% menor do que ele era antes. Então, é só a gente esperar ele comprimir o vídeo, e é só a gente baixar. Então, depois de baixar, é só a gente pegar esse vídeo que a gente acabou de comprimir e colocar dentro do nosso projeto. E aqui, se eu der Play no vídeo, a gente vai ver que ele não mudou nada, ele continua exatamente a mesma coisa com a mesma qualidade, só que muito mais leve. Então, a gente vai fazer um prompt bem simples mesmo, que vai ser pegar o vídeo antigo, jogar ali no prompt e falar, substitua esse vídeo por esse novo mais leve, e vai jogar o nosso novo vídeo ali. Pronto, a IA já modificou e falou que o tamanho do arquivo foi reduzido de 3.75 MB para 1 MB, ou seja, mais de 2 MB de economia aqui. E a gente entrando aqui no nosso site, a gente percebe que não mudou nada.

**[07:06]** O vídeo continua exatamente a mesma coisa, com a mesma qualidade, e ninguém vai perceber que o nosso arquivo está comprimido. Na próxima aula, a gente vai fazer o mesmo tipo de revisão, mas com outra coisa que todo mundo adora colocar nos sites, que são as animações, transições e os efeitos nos textos.

---

← [Corrigindo a responsividade do site](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a02-corrigindo-a-responsividade-do-site.md) · [Transições suaves e carregamento inteligente](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a04-transicoes-suaves-e-carregamento-inteligente.md) →
