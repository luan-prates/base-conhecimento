---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Preparando o site para aparecer no Google"
aula: 1
titulo: "O cartão de visitas do seu site"
duracao: "05:17"
status: transcrita
conteudo_id: 78004
video_id: "09a5cbaf-3b0c-4eca-97c4-b7c0d5379063"
temas: []
---

# O cartão de visitas do seu site

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Preparando o site para aparecer no Google](ad04-m05-preparando-o-site-para-aparecer-no.md)

← [Rumo à nota verde: a rodada final de otimização](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a05-rumo-a-nota-verde-a-rodada-final-de-otimizacao.md) · [Preparando o link para o WhatsApp e as redes sociais](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a02-preparando-o-link-para-o-whatsapp-e-as-redes.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** O nosso site já tá no ar, funciona em diferentes tipos de tela, carrega rápido, tem imagens e vídeos otimizadas, mas ainda existe uma primeira impressão que acontece antes mesmo da pessoa entrar no nosso site. Quando uma pessoa encontra uma página no Google, geralmente ela vê um título, uma descrição, uma imagem e até mesmo um link. Quando ela recebe um link pelo WhatsApp ou encontra um post com um link, também é muito comum a gente ver uma prévia daquele site, ou uma prévia de uma imagem referente àquele site. E esse conjunto funciona como se fosse um cartão de visitas do teu site. Ou ser, então se ele tá vazio, cortado ou com informações genéricas, o site já perde a clareza muito antes do primeiro clique. Nessa aula, então, a gente vai configurar as principais informações de todas as páginas do nosso projeto. O título precisa explicar de forma clara o que existe naquela página e a descrição deve complementar o nosso título.

**[00:50]** Então aqui não é o espaço pra te ficar repetindo palavras-chave ou fazer promessas que o teu site não vai cumprir. E a gente também precisa lembrar que cada página tem uma função diferente no teu site. A primeira página, por exemplo, do nosso projeto, vai mostrar um geral da nossa caneta. A segunda página é um catálogo de modelos de todas as canetas que existem. E a terceira página mostra os detalhes da caneta escolhida pelo catálogo. Se todas as páginas tiverem o mesmo título, a mesma descrição, as mesmas tags, tanto os visitantes do nosso site quanto os mecanismos de busca vão ter mais dificuldade em entender o que é aquela página. E quanto maior a dificuldade, mais o mecanismo de busca pune o ranqueamento orgânico por conta disso. Quanto menos claro for o teu site e os metadados dele, pior vai ser o teu ranqueamento. Então a primeira coisa que a gente vai fazer vai ser criar os títulos e as descrições de cada página.

**[01:38]** No Astro, a gente não precisa ficar repetindo as tags de título e de metadados. A gente vai criar essas variáveis no layout principal pra que cada página possa utilizar o seu próprio título e seus próprios metadados. E a gente vai jogar esse simples prompt aqui pra IA. Ajuste o componente layout.astro pra receber as próprias title, description e canonical URL. Crie fallbacks genéricos da marca ArtTools caso a página não envie dados. Adicione as tags title, description e o canonical link. E também ele vai enviar os ícones. Então a gente vai dar um enter e vai esperar com que a IA faça tudo sozinha. Pronto, a IA já terminou e o que ela fez aqui pra gente? Agora o título, a descrição e a URL, elas dependem de cada página. Ou seja, cada página vai poder fornecer esse tipo de coisa pra gente.

**[02:24]** Então aqui, por exemplo, no nosso layout, a página já tem um título. Agora se a gente vier na página 2 aqui, que é a nossa página de catálogo, ela também tem um título diferente da página 1. E a página 3, ela também vai ter o seu próprio título. E aqui no caso, esse título vai depender de acordo com o modelo da caneta que você escolheu. Mas ainda tá faltando, por exemplo, a descrição de cada página. Então o prompt que a gente vai jogar agora vai ser o seguinte. Atualize as três páginas do projeto pra passar as props de SEO para o layout. Index astro, que vai ser a nossa página inicial. Eu quero um título focado na apresentação da caneta e proposta de valor, o mesmo pra descrição. Isso aqui depois tu pode mudar pro teu projeto, é só explicar pra Inteligência Artificial o que vai ter na tua primeira página. Página 2, que é a nossa página de catálogo. Eu quero um título e descrição sobre a coleção completa da ArtTools, perfeito?

**[03:11]** Página 3, que é a nossa página de detalhes da caneta que eu escolhi. Título focado na caneta específica e na chamada para o formulário de aviso do estoque. Avise-me, o mesmo pra descrição. Então, fechou? É isso aqui que eu vou jogar pra IA e aí vamos ver o que ela vai retornar. Beleza, esse foi o resultado. Ele já colocou um título diferente pra nossa página inicial, já colocou uma descrição específica pra nossa página inicial. Na página 2, ele já colocou ali a coleção completa da canetas e instrumentos de precisão, já colocou uma descrição perfeita pra nossa página de catálogo e também já colocou um título e descrição pra nossa página de detalhes da caneta. Com a tag avise-me quando chegar. Perfeito, vamos rodar esse projeto pra ver se de fato ele alterou isso aí. Então aqui, de fato, nós temos um título e agora quando eu trocar de página, esse título tem que mudar. Perfeito, tá funcionando, mudou. E agora se eu escolher uma caneta, esse título também tem que mudar.

**[04:00]** Beleza, e condiz com a caneta que eu escolhi. Então o título tá funcionando de acordo com a caneta que tu escolhe e tá mudando também de acordo com a página. Então funcionou. E por fim, a gente vai configurar o nosso favicon, que é o ícone que aparece lá na aba da nossa página. No nosso caso, a gente tem um ícone padrão do astro. A gente vai trocar isso e vamos colocar um ícone de caneta. Uma dica pra ter o ícone ser otimizado, a gente tem que utilizar a extensão .ico, ao invés de usar png ou jpeg. Tu pode entrar em qualquer site de conversão de imagens. Eu vou usar esse convert, que é totalmente gratuito. Então é só selecionar a imagem e colocar pra converter pra .ico. Pronto, ele já converteu, então é só clicar em download. E agora a gente vai pegar esse ícone novo, vai jogar na pasta public. Esse era o nosso ícone antigo, então eu vou renomear ele só pra gente não perder. Vou deixar favicon2.

**[04:46]** E o nosso favicon original vai ser aqui. Pronto, agora que a gente já mudou o nosso ícone, só vamos garantir que funcione de verdade. Então é só arrastar ele pra cá e pedir, utilize isso como ícone das páginas. Perfeito, a IA já atualizou pra gente, então é só a gente reiniciar o servidor e automaticamente a gente vai ver o novo ícone ali nas nossas páginas. Se a gente trocar pra qualquer página, a gente vai ver o nosso novo ícone. E agora, na próxima aula, a gente vai preparar o nosso link pra quando ele for compartilhado pelo WhatsApp ou em alguma rede social.

---

← [Rumo à nota verde: a rodada final de otimização](../m04-velocidade-o-site-que-carrega-num-piscar/ad04-m04-a05-rumo-a-nota-verde-a-rodada-final-de-otimizacao.md) · [Preparando o link para o WhatsApp e as redes sociais](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a02-preparando-o-link-para-o-whatsapp-e-as-redes.md) →
