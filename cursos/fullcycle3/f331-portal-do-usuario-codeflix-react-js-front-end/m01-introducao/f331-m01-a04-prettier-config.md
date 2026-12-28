---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 4
titulo: "Prettier Config"
duracao: "10:08"
status: transcrita
conteudo_id: 11182
video_id: "68676076-2c3e-4476-a41d-ad64987e7649"
temas: []
---

# Prettier Config

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Introdução](f331-m01-introducao.md)

← [Projeto Inicial](../m01-introducao/f331-m01-a03-projeto-inicial.md) · [Tailwindcss Utility First](../m01-introducao/f331-m01-a05-tailwindcss-utility-first.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Então galera, vamos dar continuidade aqui ao nosso curso e na última aula a gente falou um pouquinho do setup, como é que a gente começou o nosso projeto com o Next.js e agora eu quero dar continuidade, agora falando de uma das novidades que muita gente me pediu e eu queria trazer para vocês e explicar direitinho aqui o porquê que a gente está utilizando, como é utilizado, explicar alguns conceitos que não são básicos, mas são conceitos importantes para que a gente adicione aqui na nossa aula. Então, nessa aula o que a gente vai fazer? A gente vai aprofundar um pouquinho no Tailwind e a gente vai aprender fazendo, que eu acho que é a melhor forma de aprender, e a gente vai explicar um pouquinho dos conceitos iniciais do Tailwind, falar um pouquinho de como melhor organizar as classes e de como é que a gente pode fazer um setup do Tailwind para ficar bem produtivo, beleza?

**[00:54]** Então, vem aqui comigo que a gente vai fazer isso agora juntos, tá bom? Então, olha só, eu tenho aqui o site do Tailwind, tailwindcss.com e aqui ele explica mais ou menos o porquê que ele é tão legal para criar sites modernos. Então, vamos fazer o seguinte, a gente vem aqui na documentação e um dos primeiros conceitos que eu queria explicar para vocês, nem conceito na verdade, é explicar um pouquinho do ferramental do Tailwind. Ele tem algumas instruções básicas de como a gente poderia instalar ele. No nosso caso, o nosso projeto já tem um Tailwind CSS, eu estou aqui com ele rodando, tá bom? Então, a gente não precisa se preocupar, mas talvez uma coisa que eu recomendo você fazer é que a gente vá aqui embaixo, a gente tem os conceitos do Tailwind, algumas ferramentas que a gente pode utilizar e aí você pode estar procurando aqui também o que a gente pode instalar com o Tailwind, as customizações.

**[01:51]** Então, deixa eu ver se eles tem aqui nessa parte da documentação. Aqui, na parte de Editor Setup, então não sei se está muito visível para vocês, vou aumentar aqui o tamanho da tela. O que acontece, a gente pode fazer o uso de Intellisense para quando a gente estiver trabalhando com o Tailwind. Isso é muito importante porque deixa a gente bem mais produtivo. Então, eu recomendo que você faça esse ponto aqui. Ele não é obrigatório, mas ele vai ser essencial para a nossa produtividade. Então, a primeira coisa que eu queria que você visse é que o Tailwind tem uma integração com o VS Code. E essa integração permite que a gente veja os nomes das funções e que a gente tenha um Intellisense. O que é o Intellisense, Vitor? Vou abrir rapidamente aqui o nosso projeto e eu vou deletar todo esse boilerplate que ele gerou.

**[02:43]** E vamos fazer o seguinte. Digamos que eu quero simplesmente dizer que esse tag main vai ter um background azul. Como é que eu faria? Se eu fosse com CSS normal, aqui no React, eu teria de criar uma classe lá no meu .css. Aqui eu teria o nosso global.css. Aqui eu diria que azul vai ser igual a um background da aquazool. No Tailwind é diferente. O Tailwind já te dá uma base de cores.

**[03:29]** Ele já deixa preparado para você todo o esquema de um design system. Então, aqui eu poderia utilizar... Vamos pensar o que eu quero mudar. Eu quero mudar o background. Então, eu vou abreviar para B. Olha só, ele me dá bottom. Ele já me dá várias opções e eu consigo ver o que cada uma delas representa. E se eu vir aqui para B e G de background, eu tenho opções de background. Se eu der o hover aqui, ele me diz exatamente o que ele vai adicionar aqui de código. E olha só que legal. A gente tem as cores, slate. Eu tenho aqui um nome específico, zinc, neutro, stone. E a gente vai aqui. Eu estou indo por todas as cores que a gente tem acesso. A gente chegou aqui no ciano.

**[04:14]** Opa, tem o blue. E olha só que legal. Aqui eu vejo que eu tenho níveis de cores diferentes, que essa é a linguagem que o Tailwind nos fornece. Então, a gente vê que tem aqui, por exemplo, um background azul, com basicamente uma opacidade 1, 50 e 100. Ele vai ficando mais escuro, vai ficando mais escuro, até a gente chegar no 950, que é o último valor. E se eu fizer isso, olha só, todo o meu background agora foi movido para aquela cor. Então, para a gente ter acesso a esse IntelliSense, a gente tem que vir aqui e instalar essa extensão que é oficial. Então, você pode clicar aqui. Eu já tenho ela instalada, então não vou instalar, mas você pode clicar aqui e instalar ela.

**[04:59]** E aí você vai ter acesso a Linting, você vai ter acesso ao Hover Previews, que foi o que eu acabei de mostrar. Se eu vim aqui, o que é P24? Eu não tenho ideia. Eu venho aqui e no VSCode, ele está me dizendo que ele vai adicionar um Padding, utilizando RAM, ou seja, utilizando as melhores práticas, que vai equivaler a 96 pixels. Então, ele vai aplicar um Padding de 24 pixels para cada lado. Olha só que legal. E a gente também tem aqui o nosso Syntax Highlight, ou seja, eu consigo ver, caso eu adicione uma cor branca, por exemplo, olha só, eu consigo ver aqui no meu VSCode exatamente a cor que esse BG White está representando.

**[05:46]** Isso porque a gente pode sobrescrever essas cores também. Então, é importante que a gente esteja visualizando o que elas representam. Então, com isso, a gente já tem um setup bem legal, bem da hora. E você pode deixar ainda melhor outra coisa que eu recomendo fazer, que a gente utilize também o Preview. Se você não conhece, o Preview vai ser a ferramenta que vai nos permitir formatar o nosso código de forma automática e opinativa. Então, isso é muito legal, principalmente quando a gente trabalha com Teams. Então, eu julgo que hoje o Preview é uma das ferramentas fundamentais em qualquer projeto que eu vá utilizar, principalmente porque, como Tech Lead, eu preciso que os meus times, todos os projetos, eles tenham a mesma cara, que a gente possa confiar que a estilização do projeto seja igual para que todo mundo esteja no mesmo caminho.

**[06:37]** Então, por conta disso, a gente pode utilizar o Preview. Então, a gente pode vir aqui e instalar, fazer a instalação do Preview muito rápido, muito fácil. A gente cria um arquivo .json do Preview e lá a gente consegue colocar as nossas regras. E aí, eu já tenho o Preview aqui instalado, posso mostrar rapidamente para vocês. A gente tem o nosso arquivo Preview.json e você pode vir aqui, depois de copiar e colar do nosso projeto, essa configuração aqui. Basicamente, a gente está dizendo que o esquema de vírgulas a gente vai utilizar da ES6. Se a gente vai utilizar semicolons aqui, ou seja, a gente vai dar print nos semicolons, no tamanho da nossa tab de 2, a gente vai utilizar single quote, também no de ES6 e no JavaScript normal.

**[07:23]** Fora isso, a gente vai estar utilizando esse plugin aqui, que é justamente o plugin que eu queria falar para vocês. O que acontece? Antes da gente ter acesso a esse plugin, que é o Automatic Class Sorting do Prilia, o que acontecia? Você coloca aí classes de forma aleatória. Então, poderia ser que você vai vendo aqui. Eu tenho essas classes. Eu tenho flex, min-height, flex-colon, entre outras. Olha só o que acontece. Eu vou colocar esse flex-colon aqui no final. E ele nem permite, na verdade. Então, eu vou colocar aqui flex-colon. E aí, olha o que vai acontecer. Tanto quando eu colocar duplicado, ele vai me dizer, na verdade, essa classe está aplicando a mesma funcionalidade dessa outra classe, de mesmo nome.

**[08:17]** Então, remove ela. E mesmo se eu só trazê-la para cá, o que acontece quando eu salvar o arquivo, quando eu executar o meu prilia, é que ele vai dar o sorte para que todas as classes sigam a mesma ordem. Então, não importa se eu estiver em um projeto novo ou antigo, quando eu utilizar esse plugin, ele vai sempre manter as minhas classes organizadas. E ele segue essa recomendação aqui. Então, existe uma página no prilia aqui, só explicando como as classes são organizadas e qual é a ordem delas, para justamente facilitar que quando a gente leia, a gente saiba exatamente o que cada um está falando e que a gente possa evitar essa duplicação.

**[09:02]** Então, aqui a gente pode depois, se você tiver vontade, ler aqui exatamente como eles sugerem e você pode editar isso também. Então, com esses dois plugins instalados, agora a gente já está pronto para começar. Se você usa JetBrains, eu recomendo que você dê uma lida aqui também nesse link, que existe suporte também para o JetBrains, mas como a gente está utilizando esse code, eu vou dar ênfase nessa aqui. Beleza. Então, com isso, agora o nosso projeto aqui está basicamente estruturado para que a gente possa começar a já criar alguma interface, já pensar na nossa UI e aí, na próxima aula, a gente já vai começar a criar os nossos primeiros componentes.

**[09:47]** Beleza? Então é isso, pessoal. Eu vou ficando por aqui. Espero que você tenha curtido essa aula. Se ficou alguma dúvida, me diz aí. Me fala nos comentários. Me adicione em todas as redes sociais, vitormlnk, tá bom? Me mande lá as suas perguntas, as suas dúvidas, o que você está achando do curso. Vai ser muito legal interagir com você. Eu vou ficando por aqui. Eu vejo você na próxima. Até mais.

---

← [Projeto Inicial](../m01-introducao/f331-m01-a03-projeto-inicial.md) · [Tailwindcss Utility First](../m01-introducao/f331-m01-a05-tailwindcss-utility-first.md) →
