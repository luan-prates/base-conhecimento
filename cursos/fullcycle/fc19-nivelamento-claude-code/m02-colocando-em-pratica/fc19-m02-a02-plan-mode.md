---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Claude Code"
modulo: "Colocando em prática"
aula: 2
titulo: "Plan mode"
duracao: "09:15"
status: transcrita
conteudo_id: 18394
video_id: "628cb33e-bcbe-4b9f-b959-596cab3bfbdd"
temas: []
---

# Plan mode

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Claude Code](../fc19-nivelamento-claude-code.md) › [Colocando em prática](fc19-m02-colocando-em-pratica.md)

← [CLAUDE.md e sua importancia](../m02-colocando-em-pratica/fc19-m02-a01-claude-md-e-sua-importancia.md) · [Restaurando alterações](../m02-colocando-em-pratica/fc19-m02-a03-restaurando-alteracoes.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos dar continuidade aqui e nessa aula a gente vai falar um pouco sobre a parte de planejamento, tá? Conforme eu falei para vocês, o Cloud Code, ele conta com um modo de planejamento. Apertando Shift + Tab, a gente pode ir passando aqui os nossos modos e a gente chega no modo de planejamento, tá? E num primeiro momento pode parecer algo super simples e até que eu não preciso utilizar, mas na verdade... Esse cara aqui é o responsável, na verdade, é um dos responsáveis que vai garantir a qualidade do resultado final de qualquer coisa que você esteja trabalhando. Por quê? Porque quando eu peço algo para a minha IA, o que ela vai fazer? Ela vai me devolver. E neste caso, neste ambiente que a gente está utilizando aqui, geralmente, o que a gente pede é implementação de alguma coisa, certo? E aí, o que vai acontecer?

**[00:53]** Vai me devolver com o código. Só que vai me devolver o quê? Como? Se não houve nenhum tipo de planejamento daquilo que a gente deseja executar. Então, a diferença aqui é que, através do Play Mode, eu consigo fazer com que, ao invés de cuspir código aleatório, eu vou primeiro definir um planejamento do que eu desejo executar, de como eu desejo executar, para, então... aí sim, baseado naquele plano, executar o que deve ser executado, garantindo um resultado muito mais assertivo daquilo que eu desejo. Bom pessoal, para a gente entender aqui como vai funcionar esse nosso modo de planejamento, eu vou primeiro acessar o modo de planejamento que a gente já fez, e agora eu vou pedir aqui para que a gente altere algumas coisas do aplicativo em si.

**[01:44]** Hoje, o aplicativo, como vocês puderam perceber, ele é algo muito simples, é basicamente um Hello World. Eu vou pedir, eu quero deixar a página mais bonita com um background futurístico. Também preciso de uma barra superior com um botão de login. Juntamente com um rodapé ao final da página escrito Full Cycle. Prontinho. O que ele vai fazer aqui? Agora ele vai primeiro fazer uma exploração do meu projeto, entender como tudo está organizado, entender o que existe de página, como está estruturado e tudo mais.

**[02:35]** Para isso, geralmente, é utilizado um subagente. E aí, baseado nessa pesquisa, a gente vai conseguir ler tudo isso, entender, formatar um plano de ação. E como eu disse, está sendo utilizado um subagente. A gente pode botar uma setinha para baixo aqui e entrar no nosso subagente. E a gente já está dentro dele. Aguardar o nosso agente principal para entender o que vai acontecer a partir de agora. Ele já me falou que já tem um retrato claro do que é o projeto. E a partir disso, ele pode ou não me fazer algumas perguntas. Nesse caso aqui, ele me perguntou. Apenas um botão visual. E aí, baseado naquilo que eu respondi, agora sim ele vai começar a escrita do meu plano.

**[03:24]** Note que em nenhum momento ele falou de implementação, porque o nosso foco aqui, enquanto nós estamos trabalhando com a parte de planejamento, é primeiro entender o contexto, explorar este contexto, montar este contexto de forma estruturada para depois a gente começar o processo de implementação. Vamos ver aqui o que ele vai me trazer. E prontinho. Olha só. Então, agora, o que aconteceu? Eu tenho um plano de mudança do visual para algo mais futurista. Então, ele me traz um contexto, me explica o que é, como funciona e tudo mais. Me traz a stack. Me fala quais são as mudanças, aonde que essas mudanças vão afetar e como será a mudança. Por fim.

**[04:18]** Ele me lista os itens que vão ser afetados e forma um critério de aceite. E o que seria esse critério de aceite? É o seguinte, olha só, para garantir que tudo isso que eu falei em cima realmente está funcional, eu vou garantir a existência do meu .env e da minha variável, vou garantir que o servidor esteja rodando e vou conferir. Baseado nesses dois itens acima, se o background é futurista, se a barra superior realmente existe ou não, se o card central é elegível, se o rodapé foi criado e está fixo ao final da página e se a gente trabalha com algo responsivo ou não. Inclusive, se você reparar, ele até adicionou, ele conseguiu entender o contexto e adicionar um edge case aqui da parte de responsividade.

**[05:06]** Afinal de contas, tem que funcionar também a nível mobile. Opcional, ele me pediu também para que a gente rode ali um run build. Então, nota o que aconteceu aqui, galera. Ao invés de eu sair cuspindo o código, escrevendo o código, eu primeiro, opa, vamos fazer isso aqui, tem que funcionar dessa forma, eu tenho que ter critérios claros para a minha verificação, para então eu começar a executar. E aí, ao terminar a execução, eu vou rodar essas verificações para garantir que realmente faz sentido ou não. E uma outra coisa que é mais legal ainda. É que se você vir aqui. A gente consegue editar o nosso plano direto no Visual Studio Code. Isso porque para cada plano que é gerado, o Cloud Code escreve de fato um arquivo. E está lá dentro da raiz do Cloud.

**[05:59]** Perfeito? Agora basta eu entender o que eu quero fazer. Se isso aqui for exatamente aquilo que eu pedi. O que eu vou fazer? Eu vou começar. O processo de implementação. Então, Yes, com Bypass Permission, que é aquele modo onde eu não tenho nenhum tipo de pergunta, ele simplesmente vai rodar, ou Yes, que é o modo de Accept Edits On, no qual eu tenho que garantir. Aprovar cada edição quando necessário, beleza? Se, porventura, o plano ainda não está legal, eu tenho mais duas opções. Posso refinar com Ultra Plan, ou posso vir aqui, E começar a pedir mais coisas para o Cloud. Ou começar a ajustar aquilo que ele me falou. Exemplo.

**[06:46]** Poderia pedir que o background futurista não ficasse dentro da main. Que ele girasse uma nova classe e tudo mais. E ele iria entrar em loop de novo. Fazer essa análise. Fazer essa correção. E me traria um novo plano. Beleza? No nosso caso. Como eu gostei do que ele sugeriu para a gente. Eu vou pedir para que ele execute. E aí a gente vai aguardar. E entender o que vai acontecer. Preferir executar. Sem nenhum tipo de aprovação. Ele vai rodar aí. E a gente vai ver qual vai ser o resultado. E agora com o resultado já finalizado. O que a gente vai fazer? Nós vamos abrir um novo terminal. E vou executar aqui o npm run dev. Deixa eu só acessar a nossa pastinha. E agora sim. Npm run dev. Como já está em uso. Muito provável.

**[07:35]** E que se eu abrir aqui o nosso browser e digitar localhost 4000, eu tenho agora o meu resultado. E veja bem que agora está muito mais futurista conforme aquilo que a gente havia pedido. Temos aqui o nosso rodapé, temos aqui o nosso login e aparentemente tudo certo. Então, dessa forma, a gente consegue planejar ações claras, com critérios claros de aceite e garantir que ao invés do Cloud simplesmente inferir coisas e começar a escrever, a gente dá um passo atrás e fala o seguinte, opa, eu quero fazer isso dessa forma, me ajude a planejar para então realizar as minhas ações. Garantindo assim, então, um resultado muito mais assertivo daquilo que a gente está planejando a execução, certo? Está planejando a implementação, na verdade, né? E para a gente finalizar um único...

**[08:28]** ponto aí de atenção, é que em features reais, a tendência é que a gente queira planejar a feature por completo. E na verdade, a melhor forma da gente trabalhar é separar etapa por etapa. Então pensa que uma feature, ela tem a etapa de dados, ela tem a etapa de back-end, ela tem a etapa dentro do back-end específico da regra de negócio, temos a parte de front-end, temos a parte de UI, do front-end, temos a parte de design do front-end, então tenta trabalhar de uma maneira granular, para que você consiga trabalhar de forma mais assertiva possível, trabalhar de maneira mais assertiva possível, beleza, pessoal?

---

← [CLAUDE.md e sua importancia](../m02-colocando-em-pratica/fc19-m02-a01-claude-md-e-sua-importancia.md) · [Restaurando alterações](../m02-colocando-em-pratica/fc19-m02-a03-restaurando-alteracoes.md) →
