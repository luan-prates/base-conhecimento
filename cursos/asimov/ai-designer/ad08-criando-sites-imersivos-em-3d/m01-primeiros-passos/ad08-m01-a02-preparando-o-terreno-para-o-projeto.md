---
tipo: aula
curso: "AI Designer"
disciplina: "Criando Sites Imersivos em 3D"
modulo: "Primeiros passos"
aula: 2
titulo: "Preparando o terreno para o projeto"
duracao: "04:37"
status: transcrita
conteudo_id: 84677
video_id: "ba00c9c3-090e-4887-ac79-2f2a74d7d2da"
temas: []
---

# Preparando o terreno para o projeto

[AI Designer](../../00-ai-designer.md) › [Criando Sites Imersivos em 3D](../ad08-criando-sites-imersivos-em-3d.md) › [Primeiros passos](ad08-m01-primeiros-passos.md)

← [O que faz um site parecer imersivo](../m01-primeiros-passos/ad08-m01-a01-o-que-faz-um-site-parecer-imersivo.md) · [Animações na ordem certa](../m02-dando-vida-com-movimento/ad08-m02-a01-animacoes-na-ordem-certa.md) →

Material: <https://3d-arquiteto.vercel.app/material>

## Transcrição

**[00:00]** Beleza, agora que a gente já sabe o que vai fazer no curso, a gente vai preparar, então, a nossa base do nosso projeto. O objetivo dessa aula é chegar no final dela com o Astro configurado e o React integrado. E, além disso, a gente vai utilizar o Island do Astro, que vai nos acompanhar o projeto inteiro para transformar esse site num site leve. A primeira coisa que a gente vai fazer, então, vai ser criar o nosso projeto em Astro, que é muito simples. É só rodar o comando astro arroba latest. Agora vocês vão definir o nome do projeto de vocês, que no meu caso vai ser arquiteto, e pode selecionar a primeira opção mesmo. Pode clicar em instalar dependências, pode clicar para inicializar o novo repositório no Git, e aí é só esperar terminar de configurar o nosso projeto em Astro. Agora que a gente já tem os arquivos iniciais do nosso projeto, a gente vai abrir o Antigravity, que vai ser o editor de código com o ia que a gente vai utilizar para conseguir editar o nosso site.

**[00:46]** Pronto, agora que a gente já tem o projeto aqui no Antigravity, eu só vou dar npm run dev para a gente conseguir ver o que está acontecendo. E aqui a gente tem o nosso site, então, em branco. Agora, o que a gente vai fazer? A gente vai pedir para a IA instalar o React nesse projeto. E a IA que eu vou utilizar vai ser o Gemini 3.6 Flash mesmo. Pronto, a IA já instalou o React no nosso projeto, ela instalou alguns projetos, e atualizou já alguns arquivos para que funcione com o React. Agora, só para a gente conseguir passar para o próximo passo, eu vou pedir para ele criar duas dobras genéricas aqui para o nosso site. Crie as duas primeiras dobras de um site para arquitetos. Mais para frente, então, a gente vai editar essas duas dobras e vai construir o site de fato.

**[01:35]** Isso aqui é somente para a gente conseguir configurar o nosso projeto para usar o Astro Island. Isso porque quando a gente colocar um componente React no nosso site, ele não precisa ficar interativo automaticamente. Então, utilizando esse Astro Island, a gente vai poder escolher quando ele vai ser interativo ou não. E reparem também que a IA já está construindo o nosso cabeçalho. Muito provavelmente ela vai colocar isso aqui lá no layout. E para quem assistiu o curso de construindo sites com o Astro, vai lembrar que o cabeçalho vai se repetir no layout. Ou seja, ele não vai precisar ser recarregado toda vez que a gente mudar de página. Ele vai ser um componente estático que vai permanecer no layout para a gente. E isso é um outro benefício de se utilizar o Astro. A inteligência artificial se acha muito mais fácil do que se fosse um arquivo HTML puro. Pronto, ela já gerou, vamos ver o resultado. Tá, pelo visto ela só esqueceu de incluir o mais importante que é o visual.

**[02:21]** Então, só vou pedir para ela incluir o CSS. Tá, a IA já arrumou ali o bugzinho do CSS. Então, o site ficou assim, mas ele está com muita cara de IA ainda. Isso aqui a gente vai mudar mais para frente. O único intuito de eu ter feito isso aqui é para a gente ter a configuração do Island logo no início do projeto. Assim, a IA vai se achar muito mais fácil daqui para frente. Então, agora o que eu vou fazer? Eu só vou abrir uma nova janelinha aqui para ter um contexto menor e ser mais rápido. E eu vou colar o seguinte prompt que também vai estar no material de vocês. Atue como especialista em Astro e React. Analise o projeto e aplique estratégia de hidratação ideal nos componentes React importados, conforme a posição de cada um na página. Então, isso aqui vai garantir que o que é importante seja carregado logo no início.

**[03:07]** O que não é, pode ser carregado conforme o usuário vai utilizando a página. Então, o que eu quero que ele faça logo na primeira dobra? Aplicar a diretiva client-load para garantir interatividade imediata no carregamento da página. Ou seja, abriu a página, essa é a prioridade. Carregar a primeira dobra. Abaixo da primeira dobra, eu quero que ele faça outra coisa. Eu quero que ele aplique a diretiva client-visible para adiar o download e execução do JavaScript até que fiquem visíveis na tela. Ou seja, o conteúdo principal é a primeira dobra. Foque em carregar aquilo primeiro. Depois, carrega o resto. E eu também vou pedir para ela refatorar os imports e chamadas desses componentes nos arquivos Astro. Aplicando essas diretivas e me mostrando o código atualizado. Então, ela vai adaptar a nossa primeira dobra e os componentes da primeira dobra para carregarem de forma imediata. E o restante, ela vai configurar para carregar de forma normal conforme a pessoa vai scrollando a página.

**[03:54]** Então, vamos dar Enter para conseguir otimizar o nosso site. No momento, como a gente não aplicou ainda o 3D, a gente nem vai sentir essa diferença. Mas depois, vai fazer total diferença. E esse cuidado do Island, ele é muito importante, principalmente quando a gente começar a colocar os efeitos do GESAP e do Scroll Trigger. Quanto mais sofisticado vai ficando o visual, mais cuidado a gente tem que ter para carregar somente o que é necessário imediatamente. Pronto, a IA já terminou de ajustar. E se a gente recarregar a nossa página, a gente vai ver que não mudou nada porque o nosso site está muito leve e com cara de IA. Tá padrão. Agora que a nossa base já está pronta e a gente tem os arquivos iniciais do nosso projeto. No próximo módulo, a gente vai começar a dar vida ao nosso site. A gente vai aprender como o GESAP funciona, como o Scroll Trigger funciona. E a gente vai aplicar os primeiros modelos 3D dentro do site.

---

← [O que faz um site parecer imersivo](../m01-primeiros-passos/ad08-m01-a01-o-que-faz-um-site-parecer-imersivo.md) · [Animações na ordem certa](../m02-dando-vida-com-movimento/ad08-m02-a01-animacoes-na-ordem-certa.md) →
