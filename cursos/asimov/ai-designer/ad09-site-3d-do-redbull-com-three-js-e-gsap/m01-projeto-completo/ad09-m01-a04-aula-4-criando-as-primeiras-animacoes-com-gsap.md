---
tipo: aula
curso: "AI Designer"
disciplina: "Site 3D do Redbull com Three.js e GSAP (projeto)"
modulo: "Projeto Completo"
aula: 4
titulo: "Aula 4 – Criando as primeiras animações com GSAP"
duracao: "05:59"
status: transcrita
conteudo_id: 79852
video_id: "e5a6cf30-5f9f-41e4-ad86-6d0d3fdac063"
temas: []
---

# Aula 4 – Criando as primeiras animações com GSAP

[AI Designer](../../00-ai-designer.md) › [Site 3D do Redbull com Three.js e GSAP (projeto)](../ad09-site-3d-do-redbull-com-three-js-e-gsap.md) › [Projeto Completo](ad09-m01-projeto-completo.md)

← [Aula 3 – Extraindo o máximo de cada referência](../m01-projeto-completo/ad09-m01-a03-aula-3-extraindo-o-maximo-de-cada-referencia.md) · [Aula 5 – Criando backgrounds animados](../m01-projeto-completo/ad09-m01-a05-aula-5-criando-backgrounds-animados.md) →

Material: <https://redbull-3d-asimov.vercel.app/material>

## Transcrição

**[00:00]** Agora, então, a gente vai criar a próxima dobra que vem abaixo dessa primeira. E eu quero que ela seja fortemente inspirada nessa página aqui do Red Bull, onde a latinha vai descendo, o card vai se expandindo, vai mostrando algumas informações, até que o card ocupa metade laranja e a outra metade é informação. Isso que é o que a gente vai fazer agora. O melhor jeito de fazer isso aqui é extraindo o design system dessa página. E por isso eu recomendo usar essa ferramenta aqui, que vocês já devem ter utilizado em outros cursos, que é para extrair e baixar o site para poder extrair o design system dessa página. Então a gente vai pegar esse link e a gente vai jogar aqui para poder baixar o site. Eu já tenho esse site baixado, então não vou baixar de novo, mas eu vou fazer todo o passo a passo do que você tem que fazer depois que você já baixou. Então, o conteúdo que a gente baixou, a gente vai tirar do zip e vai arrastar a pasta aqui para dentro do Red Bull site.

**[00:49]** Pode ser copiar folder, a gente vai copiar a pasta ali para dentro. E agora a gente tem uma nova pasta, aonde eu renomei já de inspiration, porque é a inspiração que eu trouxe. E daí já vem ali o index.html, que é toda a página que foi baixada por aquela ferramenta, e mais todos os outros arquivos que vieram junto. E agora o que a gente vai fazer? Deixa eu abrir esse index.html para vocês verem como que está. Então a gente tem esse site aqui, que foi o que a gente acabou de baixar, e a gente tem todas as animações que a gente precisa. Mas eu só quero copiar essa dobra aqui, aonde a latinha vem descendo, e essa outra aqui. Então o que eu vou fazer? Eu vou clicar em F12 e vou inspecionar esse elemento para descobrir que dobra é essa, como que ele está no código. E eu vou clicar em editar como HTML e vou copiar. Eu vou voltar aqui no nosso editor de texto, abrir um novo chat e eu vou jogar aqui dentro.

**[01:38]** Antes de jogar eu só vou pedir para a IA fazer um negócio. Pode copiar essa dobra em .astro e colocar ela abaixo da nossa primeira dobra. E a outra parte que eu quero copiar desse código é essa outra dobra aqui. Deixa eu só ver onde é que começa. E é justamente essa aqui. E aqui em cima eu vou jogar também o arquivo HTML padrão para ele se basear melhor. E pronto, vou dar enter. Agora é só esperar a IA trabalhar e a gente vai ver qual foi a resposta, se foi boa ou não. Perfeito, a IA já fez ali. Vamos ver agora qual foi o resultado que ela fez.

**[02:27]** Então abaixo aqui a gente já tem ali o que ela acabou de copiar. Perfeito, a única coisa que ficou faltando foi aquele card que vai se expandindo, que é o que eu vou falar agora. Antes de eu falar, eu vou voltar aqui e eu vou tentar copiar exatamente os elementos que ela deixou faltando. Esse elemento card laranja com a latinha descendo ficou faltando. Traga esse elemento mais comportamento mais animações. E agora a gente vai esperar a IA trabalhar de novo e ver se ela retorna o componente que ficou faltando.

**[03:14]** Perfeito, vamos ver o resultado então. Pronto, agora ela trouxe ali o elemento que estava faltando. E conforme eu vou scrollando para baixo, esse quadrado vai aumentando. Perfeito, é exatamente isso que eu quero. Mas o que eu quero é não ter essa imagem aqui, eu não quero essa imagem. E o que eu estou pensando é trazer esse elemento 3D descendo e se encaixando exatamente aqui no lugar dessa imagem. Vamos pedir para a IA fazer isso. Ao invés da imagem da latinha mais a tampinha ring dela, você consegue fazer o modelo 3D da Hero ir descendo e se encaixar exatamente na posição da imagem atual.

**[04:05]** E agora vamos esperar a IA trabalhar de novo. Tá, a IA já gerou ali, vamos ver como ficou o resultado. A gente tem uma garrafinha ali. Conforme eu vou scrollando, a latinha desceu, tem alguns bugs ali. Mas ela conseguiu se encaixar ali perfeitamente no quadrado. Vai se expandindo. Perfeito, é exatamente isso que eu quero. Mas está com alguns bugs. Então eu vou tirar alguns prints exatamente desse bug. E vou pedir para a IA corrigir esses pontos. Tem alguns bugs no movimento. Deixe mais fluido e otimizado. Garanta que a latinha não fique cortada.

**[04:51]** Não teleporte. E acompanhe de forma fluida o scroll. Vamos esperar a IA trabalhar de novo e vamos ver o resultado. A IA já terminou de resolver esse bug, vamos ver se ela realmente conseguiu. E agora conforme eu scrollo, vamos ver. A latinha já desce com a gente, entra no bloco ali e o bloco se expande. Então agora está perfeito. A única coisa que eu quero mudar é a cor desse bloco que tem que ser de acordo com o sabor da latinha. Então ao invés do bloco ser fixo laranja, faça ele mudar de cor de acordo com o sabor escolhido. E agora vamos esperar a IA terminar de resolver isso aqui.

**[05:39]** Finalizado, vamos ver o resultado. Aqui a gente já viu que desceu e ficou azul. Vamos ver em outro sabor agora. Vamos testar o purple. Perfeito, é exatamente isso que eu quero. Na próxima aula a gente vai criar a próxima dobra que vem abaixo dessa aqui. Essa latinha vai ter que se expandir e a gente vai criar algumas animações diferentes para o background.

---

← [Aula 3 – Extraindo o máximo de cada referência](../m01-projeto-completo/ad09-m01-a03-aula-3-extraindo-o-maximo-de-cada-referencia.md) · [Aula 5 – Criando backgrounds animados](../m01-projeto-completo/ad09-m01-a05-aula-5-criando-backgrounds-animados.md) →
