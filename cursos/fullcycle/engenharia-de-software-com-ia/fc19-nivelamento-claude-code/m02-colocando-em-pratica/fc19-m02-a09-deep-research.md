---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Claude Code"
modulo: "Colocando em prática"
aula: 9
titulo: "Deep research"
duracao: "09:20"
status: transcrita
conteudo_id: 18401
video_id: "ac2dc419-4a1d-424f-988e-6e50e5dfcdd0"
temas: []
---

# Deep research

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Claude Code](../fc19-nivelamento-claude-code.md) › [Colocando em prática](fc19-m02-colocando-em-pratica.md)

← [Loop](../m02-colocando-em-pratica/fc19-m02-a08-loop.md) · [Dynamic workflow](../m02-colocando-em-pratica/fc19-m02-a10-dynamic-workflow.md) →

## Transcrição

**[00:00]** Bom pessoal, então o que a gente vai fazer nesta aula? Nós vamos falar de uma outra funcionalidade que se chama Deep Research. E este cara vai te ajudar bastante em momentos onde você precisa fazer um apanhado de como atuar em determinada situação, em determinada feature, em determinada tarefa que você está ainda com dúvida, não sabe muito bem como ela será executada efetivamente. Então, o barra... Deep Research. Ela é uma funcionalidade também embutida no Cloud Code. Porém, a primeira coisa que vocês devem saber é que ela deve ser utilizada com muita cautela, tendo em vista que ela consome bastante o limite do seu plano, porque ela acaba gastando muitos tokens.

**[00:49]** Basicamente, esse cara vai conseguir trazer e sintetizar diversos ângulos de algo a ser resolvido. E vai te permitir analisar da melhor maneira possível aquilo que encaixa melhor na sua solução. Quando a gente está trabalhando de forma normal aqui no dia a dia, o que a gente tende a fazer? A gente vai fazer um prompt normal e aí nós temos uma resposta sequencial. Mesmo que ele vá utilizar tools como o websearch e coisas assim para fazer uma busca externa e te trazer coisas ali. que vai te ajudar na execução daquela determinada tarefa, na execução daquela dúvida, vamos dizer assim, o Deep Research vem com uma característica um pouco diferente. Por quê?

**[01:36]** Porque ele vai disparar vários agentes em paralelos, na verdade, subagentes, e cada subagente vai partir do zero. Vai fazer pesquisas específicas e, no fim, ele vai te trazer tudo sintetizado. Então, conforme eu disse para vocês, A gente vai ter uma pesquisa em múltiplos ângulos para a execução, resolução da tarefa ali que você está fazendo essa pesquisa. E, por fim, nós vamos ter uma sintetização de todos os ângulos para que a gente consiga chegar em um resultado. Óbvio, esse resultado ainda precisa ser revisado por você para entender se faz sentido aquilo que está sendo proposto ou não, para que você consiga dar seguimento ali. E aí, o que acontece? Como cada subagente vai fazer a sua pesquisa, vai cruzar todos esses dados e vai sintetizar, a gente tem ainda um processo que acontece nesse meio. Ou seja, cada achado vai conferir o outro, checando ali possíveis contradições que vão aparecer e tudo mais.

**[02:38]** E uma outra coisa interessante, pelo fato de que a gente está trabalhando com subagentes, o nosso agente principal, que é a sessão em si, ele acaba atuando como um orquestrador. Eu já mostro aqui para vocês na prática, mas você vai perceber que ele vai disparar múltiplos subagentes. Então, esse cara aqui acaba sendo o nosso orquestrador e coordena como os subagentes vão explorar. E por fim, a gente vai ter então o resultado com as citações, os itens mais confiáveis. E conforme eu disse, é claro que a gente precisa revisar também. Beleza? Então, vamos lá. Para a gente entender melhor na prática, o que nós vamos fazer? Eu já preparei aqui um pequeno prompt também, que vai nos permitir fazer um deep research.

**[03:26]** E a gente vai continuar naquela linha do design system, ok? Então, eu vou pegar esse meu prompt e vou colocar aqui para a gente começar a trabalhar nele. O que é esse meu prompt? Basicamente, eu vou trazer estratégias de design, tá? Lá para 2026, atualmente. Utilizando tokens semânticos, itens primitivos, um formato específico, ferramentas de build e como versionar tudo isso aí. Aí ele vai me fazer um apanhado de tudo e ainda eu quero recomendações de como utilizar tudo isso aqui em times pequenos. Vou pressionar o meu Enter e agora a gente vai entender o Deep Research funcionando na prática. Primeira coisa que vai ser feita então é o que? É começar o processo de busca.

**[04:14]** Dá uma olhada aqui, a gente já tem um subagente. E aqui dentro, a gente vai começar a trabalhar com a nossa busca. Então, o escopo já foi feito. Depois, eu estou no processo aqui de busca. Depois, eu vou fazer o processo de captura, de gather, de todas essas informações, verificações, contextualizações. E vou, por fim, verificar e sintetizar e trazer para o meu orquestrador, que seria o meu... a minha sessão principal. Pressionando o ESC aqui, a gente consegue voltar na nossa sessão principal. Então, o que a gente vai fazer? Vamos aguardar e verificar o resultado. Então, voltando aqui rapidamente, vamos dar uma olhada como é que está aqui o nosso resultado. Então, já foi feito o search, já fez aqui o fit e agora estamos no processo de verificação, que é aquilo que eu havia falado para vocês. Terminando isso aqui, a gente vai para o processo de síntese e aí nós temos o resultado. Por enquanto...

**[05:11]** Vamos aguardar aí. Show de bola, pessoal. Então, olha só, já temos aqui o nosso relatório, né? E aí você pode perceber que ele vem muito bem descrito. Temos aqui resumo executivo e começamos a entender ali as propostas, né? Para o nosso design system e para times pequenos em 2026, beleza? Então, vamos dar uma olhada aqui. Semântico versus primitivos. Precisamos utilizar os dois, porém, em camadas, Build Tools, e aqui a gente tem as recomendações consolidadas, né? Então, formato, arquitetura, consumo, como que eu vou consumir isso dentro dos componentes, né?

**[06:01]** React que eu vou utilizar, Build Tools, versionamento, e além disso, tem também fluxo mínimo aqui de como que eu posso começar, alguns caveats, perguntas em aberto, que eu posso dar continuidade aqui e ir baseado nessas perguntas e desenvolvendo toda essa pesquisa. E aí, baseado nisso, o que eu posso fazer? Eu posso ir aprofundando em dados específicos, em pontos específicos que eu quero ir explorando e tudo mais. Então, como vocês podem perceber, demorou praticamente 13 minutos. Como eu disse, é algo que demora, é algo que é custoso. Então, nós temos que ter bastante... cautela no uso, porque primeiro, é algo que demora, então acaba dificultando o processo do dia a dia, não é toda hora que a gente vai ficar fazendo isso.

**[06:50]** Segundo, acaba tendo um custo um pouco maior, tanto a nível de API, como também o seu consumo da sua subscription. Porém, de forma geral, é muito importante, dado alguns momentos, a gente fazer esse estilo de research para que a gente consiga ter ideias, para que a gente consiga validar alguma coisa, principalmente naquele momento. Onde nós estamos em dúvida, não sabemos efetivamente como a gente vai trabalhar em determinada tarefa ou coisas nesse sentido. Agora que a gente tem esse research, talvez você deve estar se perguntando, ok, fiz o research, e aí, o que eu faço? Como eu faço para transformar isso em uma ação? Eu vou tomar como base aqui, porque é um exemplo que todas as perguntas foram respondidas, enfim, está tudo certo. As fontes estão corretas, as perguntas já estão respondidas, estamos prontos para dar continuidade. O que eu posso fazer?

**[07:47]** Primeiro, eu posso salvar isso dentro do meu projeto. Então, salve em um .md dentro do projeto com o nome research .md. E após isso, baseado na minha pesquisa, eu posso dar um comando, um prompt, para que, com base no relatório, ingere então a estrutura inicial, por exemplo, de pastas, de tokens e também um exemplo de token semântico, primitivo e coisas nesse sentido. No fim, a ideia aqui é o quê? Eu fechar o ciclo. Então, eu tenho o processo de pesquisa, eu tomo a decisão e a partir dessa decisão eu tenho o meu processo de implementação. Inclusive, esse que eu acabei de citar, esse passo a passo, é um dos...

**[08:36]** workflows aí que o próprio pessoal da Anthropic recomenda que a gente utilize no dia a dia, sempre regrando ali quando utilizar o Research ou quando utilizar promptos mais simples que vão fazer também o processo de Research, porém utilizando tools como Web Search e coisas assim, que acabam sendo mais rápidas, beleza? Então, já temos aqui o nosso arquivo, né? O que eu faria, né? Posso pedir aqui, ele já até complementou pra mim, posso... transformar esse research em um artefato palpável. Então, posso pedir para gerar exemplos concretos do setup para dentro do projeto Next .js. Fechado? Então, é isso aí, galera.

---

← [Loop](../m02-colocando-em-pratica/fc19-m02-a08-loop.md) · [Dynamic workflow](../m02-colocando-em-pratica/fc19-m02-a10-dynamic-workflow.md) →
