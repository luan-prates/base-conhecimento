---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 19
titulo: "Removendo Todos Os Itens da Zona de Perigo"
duracao: "08:23"
status: transcrita
conteudo_id: 18129
video_id: "64f72b1b-86c3-4b52-9045-754bf6d3d62e"
temas: []
---

# Removendo Todos Os Itens da Zona de Perigo

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Abstrações e Composition](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a18-abstracoes-e-composition.md) · [Resultado Final](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a20-resultado-final.md) →

## Transcrição

**[00:01]** Bom, pessoal, agora que eu terminei essa parte que eu estava trazendo aqui para vocês, o que eu vou fazer? Primeira coisa, eu vou dar um commit. Vou dar um commit aqui. E depois desse meu commit, eu acho que eu posso fazer até um handoff para eu ter um pouquinho de contexto, mas daí a minha ideia é fazer como se a gente tivesse um prompt geral, um prompt único. que ele vai tentar tirar de uma vez ali todos os caras da zona de perigo, tá? Recomendo você fazer isso, depende muito, porque é complexo refatorar todas as coisas de uma vez dessa forma. Por outro lado, se você tem ali uma cadeia de segurança baseada nos testes, você fica mais tranquilo. Basicamente, o que eu estou querendo dizer para você é que...

**[00:57]** Não necessariamente vá cegamente pedindo para o seu sistema sair refatorando tudo e tirando da zona de perigo. Faça isso em iterações, como a gente fez um piloto, para a gente sentir se estava indo ok. E depois você pode ir aplicando de uma forma um pouquinho mais massiva, mas sempre passo a passo para evitar que você faça uma mudança muito drástica e eventualmente um detalhe ou outro possa quebrar seu sistema. Então aqui eu vou fazer um handoff e o que eu quero fazer agora é fazer uma... Refatoração geral, tirando todos os componentes da zona de perigo. Trabalhar com inversão de dependência, seguindo inclusive os padrões que utilizamos.

**[01:58]** Na refatoração do database.ts e aqui eu vou colocar veja o histórico do git, galera, uma dica aqui para você, tá? Toda vez que você for fazer algo e que você quer usar algo como base, tá? Pede para a IA olhar o histórico do Git, ele vai conseguir fazer um antes e depois, tá? Aqui nesse caso, eu estou fazendo só o handoff, eu estou gerando um arquivo para eu utilizar um contexto inicial na minha próxima iteração, tá? Mas de forma geral, às vezes eu fiz uma refatoração, às vezes eu fiz algo que seguiu um determinado padrão, né? E eu quero fazer isso novamente com outro componente, com outra classe, em outra situação.

**[02:51]** Como eu já fiz isso no passado e eu tenho o histórico do Git mostrando isso ponto a ponto, o que eu posso fazer é olhar o histórico do Git e entender o que foi feito baseado nesse padrão para você poder replicar. Então, o Git é uma forma absurdamente fantástica para que você consiga utilizar e conseguir realmente mostrar para a IA, através dos diffs dela, como que ela pode... seguir e dar os próximos passos do que já foi feito antes, beleza? Bom, galera, o Randolph criou aqui o meu arquivo para tirar as coisas da zona de perigo, ele deu um resumo do que esse cara cobre, ou seja, olhar os commits, Tirar os caras da zona de perigo, que é o snapshot atual, incluindo pontos de atenção, ciclos de inverter uma aresta via porta, Trio de utilitários.

**[03:48]** Em relação à parte de injeção de dependências, comandos, convenções, o repositório e etc. Então, eu não estou muito preocupado, como eu disse para vocês, com a qualidade do código, eu estou mais focado aqui na parte do acoplamento com esse bendito gráfico aqui nosso. Então, o que eu vou fazer agora? Aqui, no caso do Cloud, eu posso até colocar, Na realidade, o Codex tem isso também, um Go, e a minha condição é, baseado nesse meu arquivo, e no arroba... main sequence.html Seu objetivo é fazer uma refatoração ao ponto de tirar todos os arquivos, /classes, /aqui componentes da zona de perigo, tá?

**[04:49]** Dessa zona de perigo Veja, utilize o histórico do Git, utilize o histórico do Git no passado para entender o padrão e trabalhe com múltiplos agentes e no caso da refatoração, trabalhe com No final, quero garantir que meu software esteja devidamente saudável em relação ao acoplamento e suas proporções. E nesse ponto aqui, galera, eu estou colocando o gol, por quê?

**[06:01]** O gol, basicamente, ele vai ficar em loop até ele resolver esse tipo de problema. Então, acho que esse aí é um grande ponto. E, normalmente, no Go você pode também, ele recomenda, diante dessa situação, faça isso, ou caso contrário, não faça. Então, tem diversas formas de você trabalhar. O ponto que eu coloquei aqui, basicamente, é para ele realmente focar em todos esses caras. Eu posso colocar, ao terminar, Aqui, reveja, nesse caso, o nosso projeto é pequeno, né? Vou colocar, reveja todos os componentes para garantir que o software atingiu, quer dizer, para garantir que a refatoração atingiu o seu objetivo.

**[07:04]** O que eu estou dizendo com isso, galera? Pode parecer algo muito bobo, tá? Mas o que eu tô querendo dizer, muda muito do que a IA vai fazer. Porque ela vai terminar o negócio. Mas depois que ela terminar, eu passei mais um comando. Revise tudo o que você tá fazendo, tá? Existem workflows prontos para isso, etc. Se você olhar mesmo, superpowers, coisa que você aprendeu no SDD, na parte de harness, onde você tem implementado, verifique, ou trabalham com subagentes e coisas desse tipo, tá? Então, existem várias formas. Eu não estou querendo utilizar nada dessas skills tão prontas, a não ser que o Cloud carregue em relação a isso. Provavelmente, eventualmente, ele vai carregar a skill ali de code review. De trabalhar com TDD e coisas do tipo, tá?

**[07:49]** Mas perceba que eu não estou forçando a barra aqui. Eu estou querendo trabalhar de uma forma mais natural para que a gente veja esse gap trabalhando, mas que a gente não fique ali com aquela sensação de nossa, não fiz tudo automático. A ideia não era fazer tudo automático. Por isso que eu estou trabalhando de forma bem crua, aqui bem crua nos prompts, nos pedidos, mas somente para a gente entender essa ideia. Vou dar um Enter aqui. E vou aguardar essa refatoração, no próximo vídeo a gente volta e vê o que aconteceu.

---

← [Abstrações e Composition](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a18-abstracoes-e-composition.md) · [Resultado Final](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a20-resultado-final.md) →
