---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Claude Code"
modulo: "Colocando em prática"
aula: 4
titulo: "Fork de contexto"
duracao: "06:58"
status: transcrita
conteudo_id: 18396
video_id: "5b037d60-e9f4-4972-ad18-3ebb85e47136"
temas: []
---

# Fork de contexto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Claude Code](../fc19-nivelamento-claude-code.md) › [Colocando em prática](fc19-m02-colocando-em-pratica.md)

← [Restaurando alterações](../m02-colocando-em-pratica/fc19-m02-a03-restaurando-alteracoes.md) · [MCP](../m02-colocando-em-pratica/fc19-m02-a05-mcp.md) →

## Transcrição

**[00:00]** Bom galera, então vamos lá. Agora a gente vai falar de um outro comando que é super importante também e que vai te auxiliar bastante no dia a dia de trabalho, que é um carinha que se chama Fork, ok? E o Fork, pra você aí que já utiliza repositórios remotos, né, Git, GitHub, GitLab, Bitbucket, é algo basicamente parecido com aquilo que você já faz. Então vai ser muito simples da gente entender ali porque já faz parte do nosso dia a dia, tá bom? Vamos lá, o que é esse cara aqui? Ele é um recurso que, inclusive, pouca gente conhece, mas que muda completamente a forma com que você trabalha com o Cloud Code, que é o nosso fork. A ideia por trás deste cara é muito simples. Você vai conseguir criar ramificações da conversa que você está tendo atualmente, daquela sessão em específico. E aí, ao criar essa ramificação, o que vai acontecer?

**[00:53]** Você vai conseguir... Testar diferentes caminhos. Ir por diferentes caminhos. E nunca perder aquilo que já deu certo. Exatamente como funciona. O fork do GitHub. Ou de qualquer ferramenta. De controle de versão. Então. Vamos imaginar aqui um momento. Onde está tudo indo muito bem. As coisas estão. Da forma que deveriam ser. E aí. Você acha que o modelo entendeu tudo. que deveria ser feito. Só que, no meio desse contexto todo aí, você teve uma ideia um pouco diferente e aí você quer testar essa ideia e entender qual vai ser o resultado desta ideia. Só que, para evitar que você tenha que, por exemplo, utilizar um rewind para você retornar o seu histórico, o que você pode fazer? Você pode forcar essa nossa conversa e, baseado nisso, você vai... criar essa sua ideia nova.

**[01:54]** Para ficar fácil da gente entender, vamos fazer aqui um exemplo e aí a nossa ideia vai se fixar muito melhor. Então, eu estou naquela mesma sessão que a gente havia feito o rewind. O que eu vou fazer? Eu vou decidir aqui que eu quero mudar, por exemplo, a minha top bar que está aqui. Não vai ser mais preto, vamos colocar um nome qualquer e vamos alterar também a cor. A primeira coisa que eu quero é o seguinte, troque a cor da nave bar para algo mais colorido, por exemplo, porém mantendo um bom aspecto de design visual.

**[02:44]** Vamos ver aqui o que vai ocorrer, tá bom? Já temos aqui o resultado, vamos dar uma olhada de como ficou, e aí a gente já tem algo um pouco mais colorido aqui, tá? E agora que vem a sacada em relação ao fork, galera. Imagina que eu tive uma outra ideia aí, eu quero testar essa outra ideia. Só que a minha sessão, ela tá indo bem, tá executando aquilo que de fato eu gostaria que executasse. O que eu posso fazer? Primeira coisa, eu vou fazer um rename, tá? Então, eu vou utilizar aqui o comando barra rename, pra que? para que eu consiga renomear essa seção em específico, Para me ajudar a identificar qual é a sessão. Para quem não sabe, uma sessão Cloud, ela contém alguns atributos, mas a gente pode alterar um desses atributos, que é o name. Por padrão...

**[03:32]** E a gente pode resumir também as sessões através de um carinha chamado resume, aonde a gente pode resumi-la a partir do nosso ID ou também a partir do nome da sessão. Então, é uma boa prática a gente sempre trabalhar com o rename para que a gente saiba onde está cada sessão que nós estamos trabalhando. Então, eu vou colocar aqui rename e aí eu vou colocar navbar2, por exemplo. Tá? Ideal que a gente coloque um nome que faça sentido com aquilo que nós estamos trabalhando, beleza? Pronto, já renomeei e agora o que eu vou fazer? Eu vou fazer o meu fork. Para executar aqui o nosso fork, basicamente eu vou fazer um comando, barra fork, vou dar o nome aqui de navbar3 e vou pedir para que altere a cor da navbar novamente com gradiente preto e adicione uma animação do botão de login.

**[04:32]** Agora vamos lá. Aguardar aí o fork acontecer. E a partir desse fork, a gente vai conseguir. Ter ali o resultado. Note que aqui abaixo. A gente tem. A nossa sessão acontecendo. Vamos aguardar aí. Prontinho. Finalizado com sucesso. E olha só o que aconteceu. A gente já tem aqui o resultado. E a animação também já está funcional. Então, note que nós conseguimos pegar aquele contexto que inicialmente estava no nosso main, que é o nosso navbar2, e transitá-lo para uma nova sessão, já contendo esse contexto e buscando isso como referência para a inferência.

**[05:20]** Pedir a minha mudança foi feita em uma nova sessão. E agora eu tenho aqui a minha mudança. Ponto de atenção é que, quando eu estou trabalhando com fork, eu trabalho a nível de contexto. Ou seja, isso quer dizer que toda a alteração a nível de disco vai ser refletida também. Eu estou puxando ali só o contexto para testar as minhas ideias. Então, boa prática aqui é o quê, pessoal? Se tive uma ideia e quero testar, eu paro. Primeiro, faço o commit para garantir que eu tenho ali tudo seguro. Faço fork, testo. Se for aquilo que eu quero de fato, continuo a partir dali. Se não, eu já tenho aquele meu commit com tudo o que eu desejo.

**[06:09]** E aí eu posso fazer um rewind, por exemplo, e voltar para o meu checkpoint anterior, caso necessite. Então, lembre-se sempre que quando eu estou trabalhando com fork... Dentro do Cloud Code, eu estou trabalhando a nível de contexto, a nível de sessão. Toda e qualquer alteração a nível de disco, ou seja, a alteração de fato aqui nos arquivos, elas vão continuar se refletindo. O ideal, para que você não passe nenhum tipo de aperto, é trabalhar com controle também de versão a nível de disco, de código, para que você consiga utilizar... este recurso com extrema segurança, beleza? Então fica a dica aí para vocês de mais um item que é Bem importante e vocês vão utilizá-lo bastante no dia a dia aí do seu trabalho, fechado?

---

← [Restaurando alterações](../m02-colocando-em-pratica/fc19-m02-a03-restaurando-alteracoes.md) · [MCP](../m02-colocando-em-pratica/fc19-m02-a05-mcp.md) →
