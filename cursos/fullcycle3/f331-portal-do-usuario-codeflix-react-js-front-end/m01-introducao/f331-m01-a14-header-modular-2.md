---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 14
titulo: "Header Modular 2"
duracao: "06:31"
status: transcrita
conteudo_id: 11312
video_id: "9cbbc7a9-2c35-466b-ae53-41ba1905f99d"
temas: []
---

# Header Modular 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Introdução](f331-m01-introducao.md)

← [Header Modular 1](../m01-introducao/f331-m01-a13-header-modular-1.md) · [Setup De Testes](../m01-introducao/f331-m01-a15-setup-de-testes.md) →

## Transcrição

**[00:00]** Bom pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Galera, vamos dar aqui continuidade no nosso client do CodeFlix, onde a gente está agora melhorando aqui os nossos componentes, né? A gente parou um pouquinho pra fazer uma versão estável do nosso header, e aí com isso nós estamos indo passo a passo deixar ele bem mais escalável, bem mais fácil de ser testado. Um componente bem fácil do seu time trabalhar nele. Então, vamos aqui comigo que a gente vai dar continuidade. Olha só, a gente parou aqui na última aula, onde nós começamos aqui a fazer algumas melhorias, né? E uma das coisas que eu quero mostrar bem rapidinho pra vocês, porque é uma coisa que eu uso direto, assim, é um dos motivos que eu ainda não consegui sair do VS Code, é que existe algumas funcionalidades no VS Code que ajudam a gente bastante na hora do refactor.

**[00:52]** O que eu estou querendo dizer com isso? Olha só, aqui a gente dividiu os nossos componentes em componentes menores, né? Como logo, nave links, e aqui, como vocês estão vendo, a gente segue as especificações do React de criar componentes com letra maiúscula, né? E uma das coisas que eu gosto bastante desse tipo de abordagem na hora que eu estou desenvolvendo, é que me permite facilmente criar arquivos pra cada um desses componentes. Como assim, Vitor? Por exemplo, esse User Profile, ficou claro pra mim que a responsabilidade dele, aqui, né? Ela pode ser encapsulada dentro do seu próprio arquivo, que ele possa ser o seu próprio componente, né? A gente pode estar utilizando esse User Profile em outros locais. Então, com isso, eu vou vir aqui, e tá vendo esse lightbulb, né? Essa luz aqui?

**[01:41]** Eu posso vir aqui e clicar nele, né? E deixa eu só selecionar aqui. Prontinho. E aí, vai ter a opção de mover pra um arquivo. Eu já estou na pasta de componentes, né? Então, se eu clicar aqui, automaticamente, o que é que o VS Code fez? Ele criou um arquivo, já com nome, User Profile, seguindo o mesmo padrão que eu utilizei aqui para o meu componente, né? Ele já criou esse arquivo. Não só isso. Ele continuou aqui com o import, né? Ele preservou o meu import. E, dentro desse arquivo, ele importou, olha só, o React. No caso aqui, o NextImage. E ele importou, fez todos os imports que precisariam ser feitos pra que esse componente funcione.

**[02:32]** Uma das últimas coisas que eu tenho que fazer aqui, eu vou só remover esse client. A gente não precisa, né? Que esse componente seja renderizado no client aqui. Acho que ele colocou só pra motivos de compatibilidade. E esse sim é o componente que a gente vai estar renderizando dentro do nosso client. Olha só que legal. E aí, com isso, nós temos aqui, se eu vier agora na minha aplicação, olha só, ela tá funcionando normalmente. E eu posso determinar quais são os componentes que eu vou querer ter esse comportamento específico de renderizar no client. E quais são os componentes que eu vou querer que ele renderize no servidor, se possível. Então, vamos fazer a mesma coisa pros nossos próximos componentes aqui. Então, temos aqui o nosso logo. Vamos ver aqui. Vamos mover ele. Olha só que legal. Vou salvar. E aí, a mesma coisa. Eu posso abrir aqui o logo.

**[03:19]** E o React já foi importado juntamente com o NextImage, que é o que eu tô utilizando aqui. E o nosso componente continua funcionando normalmente. A nossa aplicação, no caso. E aí, eu vou seguindo fazendo a mesma coisa agora pros meus navelinks. MultiUnify. Vou salvar. E olha só que legal. Todos os componentes serão criados aqui. E com isso, o meu navelinks também eu vou vir aqui e vou remover aqui. Prontinho. Agora, uma das coisas que a gente pode fazer, a gente pode fazer essa mesma repaturação pro nosso hook. E aí, eu vou vir aqui e eu vou clicar em Move to New File. O que acontece é, ele criou sim, de fato, o arquivo, mas ele criou dentro de componentes.

**[04:06]** Eu criei uma pastinha aqui chamada hooks pra facilitar e eu vou só arrastar. E aí, com isso, o meu import já foi atualizado. Não precisei fazer nada. E com isso, nós temos aqui o nosso componente. E olha só que legal. Se a gente for ver o antes e o depois, nós temos aqui um componente muito... não muito grande, mas com um potencial de ficar grande muito alto. E aí, agora sim, a gente endereçou a questão de ser composto, criar outros componentes aqui pra ele. E também, agora ele tá lidando justamente só com o que ele precisa saber. A gente tá importando o nosso hook, nós estamos aqui importando outros componentes.

**[04:51]** E pra minha aplicação, nada mudou, o que é o ideal na hora que a gente estiver fazendo refactors. E isso me dá várias possibilidades. A primeira delas é de criar testes separados para cada um desses arquivos, caso eles precisem. No nosso caso, a gente não começou a falar de testes ainda, porque basicamente eles não têm comportamento nenhum. Eles estão simplesmente renderizando. Então, um teste muito simples e básico que a gente pode fazer aqui inicialmente seria o teste de snapshot. O que não se faz necessário no momento, porque a gente tá só começando, mas lá na frente a gente vai começar a adicionar. Uma das coisas que eu posso fazer agora, claramente, de forma bem mais simples e eficiente, eu diria, que é simplesmente vir aqui e testar o nosso useScroll. Então, na próxima aula a gente vai fazer o teste aqui pra ele. E, com isso, a separação de responsabilidade fica bem mais definida, fica bem mais legal de se trabalhar dessa forma.

**[05:41]** Então, vamos voltar aqui. E, conhecimento, a gente vai testar mais uma vez a nossa aplicação. Tá tudo funcionando direitinho, tudo como deveria ser. E é basicamente isso. Então, pessoal, eu vou ficando por aqui. Eu espero que você tenha curtido essa aula. Me fala aí nos comentários se você tem alguma dúvida, se você tá gostando, se você quer que a gente adicione algum conteúdo que você não viu aqui ainda, tá certo? Me adicione aí em todas as redes sociais. Eu vou ficar muito feliz com o seu follow. Me adicione lá no Instagram e responda as pessoas já perguntando. Então, me adicione lá, me adicione no LinkedIn também e no GitHub. Em todas elas você vai me achar como Vitor M. Alencar. Não tem erro, só tem eu. E manda lá suas dúvidas, questões e comentários. Eu vou ficar mega feliz. Eu vou ficando por aqui e eu vejo você na próxima.

**[06:26]** Até mais.

---

← [Header Modular 1](../m01-introducao/f331-m01-a13-header-modular-1.md) · [Setup De Testes](../m01-introducao/f331-m01-a15-setup-de-testes.md) →
