---
tipo: aula
curso: "AI Designer"
disciplina: "Site do relógio Venezianico com Astro (projeto)"
modulo: "Projeto Completo"
aula: 3
titulo: "Construindo a primeira dobra"
duracao: "04:56"
status: transcrita
conteudo_id: 81425
video_id: "7e40788e-340b-4886-84c6-052d0eecc594"
temas: []
---

# Construindo a primeira dobra

[AI Designer](../../00-ai-designer.md) › [Site do relógio Venezianico com Astro (projeto)](../ad05-site-do-relogio-venezianico-com-astro-projeto.md) › [Projeto Completo](ad05-m01-projeto-completo.md)

← [Encontrando boas referências](../m01-projeto-completo/ad05-m01-a02-encontrando-boas-referencias.md) · [Dominando o parallax](../m01-projeto-completo/ad05-m01-a04-dominando-o-parallax.md) →

Material: <https://venezianico-astro.vercel.app/material>

## Transcrição

**[00:00]** E agora chegou a hora de a gente começar a construir o nosso projeto. Em primeiro lugar, a gente vai precisar criar uma pasta para colocar o nosso projeto ali dentro. Depois disso, a gente vai abrir um novo terminal nessa pasta. E vai rodar o seguinte comando, npm create astro-latest. Esse comando vai criar os primeiros arquivos básicos para a gente poder criar o nosso projeto utilizando o astro. Dá enter. Daí o próximo passo vai ser somente falar o nome do nosso projeto, que no nosso caso vai ser vnzn. Então é só esperar criar os primeiros arquivos aqui desse projeto. E agora que a gente tem os nossos primeiros arquivos, é só abrir ele num editor de código. Aqui eu vou utilizar dessa vez o Antigravity. Mas vocês podem utilizar qualquer editor de código que já tenha IA embutido aqui dentro dele. Pode ser o Cursor, pode ser o Insurf, que agora se chama Devin. Eu vou utilizar o Antigravity mais por preferência mesmo. E o próximo passo que a gente vai fazer vai ser importar todos os arquivos daquele site que a gente baixou antes.

**[00:48]** E é só jogar aqui dentro do nosso projeto. E aqui eu só vou renomear para ser vnznicon-design-system. E vamos deixar assim por enquanto. Agora a gente precisa fazer o vídeo que vai ter na nossa primeira dobra, que no caso é esse vídeo aqui. E pra fazer esse vídeo é bem simples, a gente só vai precisar de três passos. O primeiro passo vai ser a gente achar a primeira imagem e a segunda imagem. Que no caso essa aqui é a primeira imagem, a gente vai salvar ela. E a segunda imagem é essa aqui, só que ela tá sem o fundo. Então a gente vai pro nosso segundo passo, que é pedir pro GPT colocar o fundo aqui dentro. E aqui no GPT a primeira coisa que a gente vai fazer então vai ser importar as imagens que a gente acabou de baixar. Essa aqui é o frame 1. O que eu vou pedir? Extraia o json do background galáctico dessa imagem. E enquanto ele vai fazendo o json eu já vou preparar o próximo prompt.

**[01:35]** Que é colocar a imagem que eu quero e pedir aplique o background desse json na imagem que eu tenho enviado. Prontos bem simples mesmo, isso aqui já vai resolver o nosso problema. Copia o json que ele acabou de gerar, joga aqui dentro e dá enter. Enquanto ele tá gerando aqui a imagem, a gente vai voltar no nosso projeto e a gente só vai deixar ele já rodando. npm run dev Só jogar isso no terminal e automaticamente a gente vai estar rodando o nosso projeto. Então ele abriu um link aqui, é só tu copiar esse link e abrir. Então a gente tem o nosso site rodando em tempo real aqui. Perfeito, a gente já tem a nossa imagem aqui do relógio no fundo galáctico. O que a gente vai fazer agora? A gente vai baixar essa imagem também e agora a gente vai em alguma IA que crie vídeos. E eu vou usar a IA do Google mesmo, é no site Google Flow. E aqui a gente vai selecionar vídeo.

**[02:21]** A gente vai selecionar o modelo vel3 quality e a gente vai selecionar frames. E aí a gente vai fazer o seguinte, a gente vai colocar como frame inicial a nossa primeira imagem e como frame final a nossa imagem gerada pelo GPT. Aqui no material do curso a gente já tem o prompt que foi utilizado para gerar esse vídeo. Então a gente vai copiar, a gente vai voltar aqui para o vel3, só arrastar o frame inicial e o frame final e jogar o prompt ali. E dá enter e é só esperar o vídeo ser gerado. E agora a gente vai ver o resultado do nosso vídeo. Perfeito, é exatamente esse vídeo que a gente vai utilizar. Se vocês não tiverem gostado do resultado, é só vocês gerarem novamente.

**[03:09]** Vou gerar mais um aqui para a gente ter duas opções. Perfeito, já gerou aqui o nosso segundo vídeo, vamos ver o resultado. E é praticamente a mesma coisa. Eu vou ficar com a primeira opção mesmo e vou colocar para baixar em 1080p mesmo. Perfeito, ele já baixou o nosso vídeo, então agora a gente vai voltar para o nosso código. E agora a gente vai arrastar esse arquivo que a gente acabou de baixar para dentro da nossa pasta assets aqui no nosso projeto. Perfeito, a gente já tem o nosso vídeo. Então aqui a gente vai fazer o seguinte, vai jogar o seguinte prompt aqui para IA. Esse prompt vai estar disponível para vocês no material do projeto. E aqui a gente vai colocar então os nossos arquivos iniciais, que vai ser o vídeo que a gente quer que utilize e também a página que a gente quer que ele edite, que é esse indexastro. Utilize o material acima. E pronto, é só esperar a IA trabalhar. E pronto, a IA já fez então a nossa primeira dobra do site. E se a gente olhar aqui, está certinho, está reproduzindo o vídeo que a gente acabou de criar.

**[03:58]** A gente vai aproveitar e já vai criar o header aqui, o cabeçalho dessa nossa página. E a gente vai pedir o seguinte, é bem simples o prompt agora. A gente vai entrar no design system, pegar esse index.html, jogar aqui no prompt e falar coloque o header dessa página index.html na nossa página que estamos criando. E aí tu pode jogar também ali a tua indexastro. E também fala que é para criar o componente. Crie o componente. Daí entra e é só esperar a IA trabalhar. A IA criou ali o header, está colocando no nosso index. Agora ela colocou o nosso cabeçalho no layout, para se repetir em todas as páginas que a gente cria daqui para frente. Está verificando se fez certo ou se encontrou algum erro. Ela provavelmente encontrou algum erro porque fez mais alguma mudança. E pronto, terminou de trabalhar aqui.

**[04:43]** E agora para a gente ver o resultado, a gente já tem então ali o nosso cabeçalho que a gente pediu para ela extrair. Perfeito. Agora na próxima aula então a gente vai fazer uma das dobras mais legais desse site que é a dobra onde tem o parallax.

---

← [Encontrando boas referências](../m01-projeto-completo/ad05-m01-a02-encontrando-boas-referencias.md) · [Dominando o parallax](../m01-projeto-completo/ad05-m01-a04-dominando-o-parallax.md) →
