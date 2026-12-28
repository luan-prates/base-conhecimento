---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 13
titulo: "Fazendo debug"
duracao: "07:10"
status: transcrita
conteudo_id: 14722
video_id: "499131f2-1eb9-4e27-b957-ea11881fa34a"
temas: []
---

# Fazendo debug

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Foward ports](../m06-vscode-e-devcontainer/f403-m06-a12-foward-ports.md) · [Github Codespaces](../m06-vscode-e-devcontainer/f403-m06-a14-github-codespaces.md) →

## Transcrição revisada pela plataforma

Continuando essa saga aqui do nosso curso de Docker para desenvolvimento, nós vamos falar agora sobre debug. É um assunto muito importante, porque, independente da forma que você trabalha o tempo inteiro com debug ou trabalha eventualmente, ter um debug integrado com a IDE é muito importante. Ele salva vidas, dependendo da situação.

Mas o ponto é que, sem o DevContainer, tem como a minha IDE fazer debug do código? Sim. Mas você vai ter que pegar cada linguagem de programação e fazer a configuração desse debug remoto. Porque vai ser a sua IDE que não está integrada com o container acessando um processo isolado. E, para cada linguagem, vão ter configurações específicas, mapeamentos e coisas do tipo. Isso pode ser um deus nos acuda.

Às vezes você vai rodar o debug amanhã e ele não está funcionando direito por alguma coisa. Até você acertar, mas mesmo assim você acaba também não tendo grande velocidade.

Então a questão com o DevContainer é que, como a IDE está devidamente integrada com o container, não tem mais esse debug remoto. Você está dentro do container. Independente do que você tiver, a gente está com a aplicação Node aqui, mas independente se você estiver com Java, com Python, com qualquer outra linguagem que o VS Code suporta, você vai fazer a sua configuração de debug da forma que está aqui no tutorial, porque você está dentro do container.

Entende a facilidade que a gente tem aqui na mão? Vamos fazer aqui um teste para ver como é simples. A gente tem aqui a parte do debug. Posso fazer aqui a execução do debug com o Node.js, mas aqui, no caso, eu nem preciso. Eu posso criar aqui o launch para o Node e tal, mas eu nem preciso desse. No caso do Node, nem preciso desse arquivo para poder brincar.

Eu vou mostrar como é simples. Como eu estou aqui com o DevContainer, a gente vai colocar um breakpoint aqui mesmo. Colocar um breakpoint aqui mesmo, um teste bem simples.

E, no caso, aqui ele tem a opção de switch, como é a questão do debug. Tem a opção de ativar o debug no modo toggle. Agora que eu lembrei. Toggle Auto Attach, por exemplo. Então eu tenho aqui os modos. Ele está desabilitado por padrão. E eu posso colocar aqui para quando eu rodar o meu Node com a flag inspect, ele rodar ali o debug.

Eu vou criar um novo comando para poder ficar mais fácil de passar essa opção. No caso do Node, eu poderia usar apenas um node aqui, mas o nodemon inspect vai permitir que, se eu mudar o arquivo, ele recarregue o servidor de novo. Então é só rodar npm run debug.

Opa, debug. Então ele ativou aqui. Só que eu tenho que voltar a porta 3000. Eu tinha feito essa mudança aqui. Pronto. Agora ele está aqui com listen na porta 3000.

A gente vem para cá e faz um localhost na porta 3000. Vou rodar de novo aqui. Às vezes acontece de colocar essa flagzinha e ela não funcionar de primeira aqui com o DevContainer.

Vou fazer o seguinte aqui. Vou fazer um rebuild. Depois que eu fiz aquela opção lá de habilitar com inspect, isso é padrão. Às vezes tem que fechar o VS Code para funcionar. Ele vai reiniciar rápido. Ou se tem alguma coisa... O que é que eu fiz aqui? Ele está chiando aqui por conta dos containers antigos.

Deixa eu ver se eu fiz alguma configuração. Eu estou rodando o dev. O runServices eu tinha comentado. Deixa eu subir de novo aqui. Acho que ele chiou porque ele estava monitorando de alguma forma esses containers.

Então, Open Folder in Container. Aqui já está direto lá na pasta. Vou jogar aqui o dev. Inclusive eu tenho que ver ali o env. Se eu não coloquei alguma coisa no env. Mas eu acredito que não.

Pronto. Já está disponível aqui. Deixa eu ver o modo Auto Attach, se ele está lá com a flagzinha do inspect. Agora aqui vou rodar o npm run debug. Agora sim.

Agora ele está aqui embaixo. Então, quando a gente acessar aqui a nossa rota... Mas eu tenho que colocar um breakpoint. Não ficou. Vou aqui no index.js e coloco o breakpoint aqui.

Então tem aquela ferramenta, aquele menu de ferramentas ali para poder lidar com o debug. E agora, voltando para cá, eu consigo ver aqui o server response, que é o que eu recebi. Tem o request também que foi recebido. Enfim, eu consigo fazer o monitoramento.

Eu não quero entrar em detalhes aqui de como manipular esse debug. Não é o objetivo do curso. Mas a questão que a gente viu aqui é que não tem que fazer configuração nenhuma, a não ser a padrão. E vai de cada linguagem você fazer a sua configuração. Às vezes tem que criar ali o launch para poder fazer algumas configurações para esse debug funcionar.

Aqui eu conseguiria manipular da forma que eu quisesse. Enfim, aqui eu vou desconectar. O debug já está funcionando. Então não tem dificuldade mais.

Mas a questão é que justamente é possível fazer sem o DevContainer. Mas aí sempre você tem que ter um passo a passo, porque não é tão linear assim. Algumas linguagens, inclusive, têm que colocar variável de não sei o quê para poder funcionar.

Então é toda essa questão dessas facilidades todas que o DevContainer dá. Um ambiente totalmente integrado com o container.

Vamos seguir nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve, 10, beleza? Continuando essa saga aqui do nosso curso de Docker para desenvolvimento, nós vamos falar agora sobre debug, é um assunto muito importante, porque independente da forma que você trabalha o tempo inteiro com debug, ou trabalha eventualmente, ter um debug integrado com a IDE é muito importante, ele salva vidas dependendo da situação. Mas o ponto é que sem o DevContainer tem como a minha IDE fazer debug do código? Sim. Mas aí você vai ter que pegar cada linguagem de programação e fazer a configuração desse debug remoto. Porque vai ser a sua IDE que não está integrada com o container acessando um processo isolado. Aí para cada linguagem vão ter configurações específicas, mapeamentos e coisas do tipo.

**[00:48]** Isso pode ser um deus nos acuda. Às vezes você vai rodar o debug amanhã e ele não está funcionando direito para alguma coisa, mas até você acertar, beleza, mas mesmo assim você acaba também não tendo grande velocidade. Então a questão com o DevContainer é que como a IDE está devidamente integrada com o container, não tem mais esse debug remoto, você está dentro do container. Então, independente do que você tiver, a gente está com a aplicação Node aqui, mas independente se você tiver com Java, com Python, com qualquer outra linguagem que o VS Code suporta, você vai fazer a sua configuração de debug da forma que está aqui no tutorial, porque você está dentro do container.

**[01:40]** Entende a facilidade que a gente tem aqui na mão? Então, vamos fazer aqui um teste para ver como que é simples, a gente tem aqui a parte do debug, posso fazer aqui a execução do debug com o Node.js, mas aqui no caso, eu nem preciso, eu posso criar aqui o launch, aqui para o Node e tal, mas eu nem preciso desse, no caso do node, nem preciso desse arquivo pra poder brincar. Eu vou mostrar como que é simples, como eu tô aqui com o dev container, a gente vai... vou colocar um breakpoint aqui mesmo, colocar um breakpoint aqui mesmo, um teste bem simples. Aí no caso, aqui ele tem a opção de switch, como que é a questão do debug, tem a opção de ativar o debug no modo Toggle, agora que eu lembrei. Toggle Auto Attach, por exemplo. Então, eu tenho aqui os modos que ele está desabilitado por padrão, aí eu posso colocar aqui quando eu rodar o meu Node com a flag Inspect, aí ele vai rodar ali o debug. Eu vou criar um novo comando para poder ficar mais fácil de passar essa opção. No caso do Node, ela poderia usar apenas um Node aqui, mas o Node.mon.inspect vai permitir que se eu mude o arquivo, ele recarregue o servidor de novo.

**[03:11]** Então é só rodar npm run debug. Opa, debug. Então ele ativou aqui. Beleza. Só que eu tenho que voltar a porta 3000, eu tinha feito essa mudança aqui. Pronto, agora ele está aqui com listen na porta 3000, então a gente vem para cá e faz um localize na porta 3000. Vou rodar de novo aqui Às vezes acontece De colocar essa flagzinha Ela não funcionar de primeira Aqui com o dev container Vou fazer o seguinte aqui Vou fazer um rebuild Depois que eu fiz aquela opção lá de habilitar com inspect, isso é padrão, às vezes tem que fechar o VS Code para funcionar ele vai reiniciar rápido ou se tem alguma coisa, o que é que eu fiz aqui?

**[04:21]** ele tá chiando aqui por conta dos containers antigos Deixa eu ver se eu fiz alguma configuração Eu estou rodando o dev, né? O runServices eu tinha comentado Deixa eu subir de novo aqui Acho que ele chiou porque ele estava monitorando de alguma forma esses containers Então, openFoldingCont container, aqui já está direto lá na pasta, então vou jogar aqui o dev. Inclusive eu tenho que ver ali o env, né? Se eu não coloquei alguma coisa no env, mas eu acredito que não.

**[05:12]** Pronto. Já está disponível aqui, beleza. Deixa eu ver o modo Auto Attach, se ele tá lá com a flagzinha do inspect, então beleza, agora aqui vou rodar o npm run debug. Agora sim. Agora ele tá aqui embaixo, então quando a gente acessar aqui a nossa rota, mas eu tenho que colocar um breakpoint, não ficou né. Vou aqui no index.js, coloco o breakpoint aqui. Então tem aquela ferramenta, aquele menu de ferramentas ali para poder lidar com o debug. Aí agora, voltando para cá, eu consigo ver aqui o server response, que é o que eu recebi, tem o request também que foi recebido, enfim, eu consigo fazer o monitoramento, eu não quero entrar em detalhes aqui de como manipular esse debug, não é o objetivo do curso, né?

**[06:16]** Mas a questão que a gente viu aqui é que não tem que fazer configuração nenhuma a não ser a padrão. Aí vai de cada linguagem que você faça a sua configuração. Às vezes tem que criar ali o launch para poder fazer algumas configurações para esse debug funcionar. Aqui eu conseguiria manipular da forma que eu quisesse. Enfim, aqui eu vou desconectar. O debug já está funcionando. Então tem dificuldade mais. Mas a questão é que justamente é possível fazer sem o dev container. Mas aí sempre você tem que ter um passo a passo porque não é tão linear assim, algumas linguagens inclusive tem que colocar variável de não sei o que pra poder funcionar então é toda essa questão de essas facilidades todas que o DevContainer dá, um ambiente totalmente integrado com o container show de bola pessoal, então vamos seguir nossa saga, é isso aí, e até a próxima

---

← [Foward ports](../m06-vscode-e-devcontainer/f403-m06-a12-foward-ports.md) · [Github Codespaces](../m06-vscode-e-devcontainer/f403-m06-a14-github-codespaces.md) →
