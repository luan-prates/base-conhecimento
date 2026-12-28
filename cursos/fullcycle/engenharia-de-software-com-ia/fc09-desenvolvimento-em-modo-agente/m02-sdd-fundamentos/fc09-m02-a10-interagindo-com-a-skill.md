---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 10
titulo: "Interagindo com a Skill"
duracao: "05:27"
status: transcrita
conteudo_id: 17774
video_id: "f142b1bf-5f52-40a0-a0d1-59ae4cbdaae6"
temas: []
---

# Interagindo com a Skill

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Detalhes finais da Skill](../m02-sdd-fundamentos/fc09-m02-a09-detalhes-finais-da-skill.md) · [Entendendo o PRD gerado](../m02-sdd-fundamentos/fc09-m02-a11-entendendo-o-prd-gerado.md) →

## Resumo da plataforma

### Chamada da skill por comando ou linguagem natural
A PRD Writer pode ser acionada como comando em ferramentas que suportam esse modo de invocação, como o Cloud Code, mas isso não é um requisito da skill em si. O ponto central é que a skill continua utilizável por linguagem natural, desde que receba os insumos que espera. Essa separação preserva a portabilidade já discutida anteriormente: a lógica da skill não depende de um modelo específico, embora qualidade, latência e consumo de tokens variem entre Codex, Gemini e outros.

### Input mínimo para iniciar a geração
Retomando a estrutura da PRD Writer já estabelecida, a interação começa com uma descrição inicial curta, mas suficiente para ancorar o problema do produto. No exemplo do VideoMax, essa entrada já define domínio, capacidades principais e uma instrução operacional de saída: gerar um PRD e salvá-lo em `docs`. Isso mostra que nem sempre é necessário passar parâmetros formais; uma descrição textual pode satisfazer os requisitos de input se contiver escopo, funcionalidades centrais e destino esperado do artefato.

### Exploração inicial de contexto em projeto Greenfield
Quando o projeto é Greenfield, a exploração inicial tende a confirmar ausência de código, documentação e PRDs prévios. Essa etapa não serve apenas para “olhar pastas”: ela calibra o quanto a skill pode inferir a partir do repositório e evita assumir contexto inexistente. No caso mostrado, a existência da pasta `docs` vazia já é um dado útil, porque informa onde o artefato final deve ser persistido sem conflito com documentação anterior.

### Reescrita do entendimento do produto
Antes de aprofundar requisitos, a skill produz um entendimento resumido do produto a partir da descrição fornecida. Essa reformulação funciona como um espelho semântico: ela confirma se upload, biblioteca de vídeos, categorias, tags e transcrição sincronizada foram interpretados corretamente. Se essa síntese sair errada, o erro ainda está barato; corrigir nessa fase evita contaminar toda a especificação posterior.

### Entrevista de clarificação em perguntas sequenciais
A fase 2 transforma uma descrição ampla em decisões explícitas por meio de perguntas uma a uma. Em vez de tentar gerar o PRD diretamente com lacunas, a skill força escolhas sobre público-alvo, contexto de uso, natureza dos vídeos e restrições operacionais. Esse formato reduz ambiguidade porque cada resposta fecha uma dimensão do produto antes da próxima.

### Decisões de produto capturadas durante a entrevista
No VideoMax, escolhas como biblioteca privada individual, suporte a aulas e reuniões, e limite de upload de 2 GB deixam de ser ideias soltas e passam a compor requisitos utilizáveis. O mesmo vale para decisões técnicas com impacto funcional, como usar Whisper da OpenAI, suportar múltiplos idiomas e aplicar detecção automática. Embora algumas dessas decisões pareçam implementação, aqui elas importam porque alteram capacidades percebidas do produto e o escopo do MVP.

### Priorização de MVP durante a clarificação
A pergunta sobre busca dentro da transcrição introduz uma decisão típica de escopo: entra no MVP ou fica para uma versão posterior. Esse tipo de clarificação impede que o PRD trate tudo como igualmente prioritário. Ao responder que a busca deve existir desde o MVP, o requisito deixa de ser opcional e passa a influenciar a definição de valor mínimo entregável.

### Iteração controlada pela granularidade desejada
A entrevista pode continuar por muito tempo porque a profundidade do PRD depende do nível de granularidade aceito pelo autor da especificação. Categorias, tags, regras mistas e outros detalhes abrem novas rodadas de refinamento sempre que ainda houver ambiguidade relevante. Na prática, interagir com a skill não é apenas “executar um prompt”; é sustentar um ciclo de esclarecimento até que o documento tenha precisão suficiente para orientar o desenvolvimento.

## Transcrição

**[00:01]** Bom, pessoal, então vamos aí colocar o nosso modo de ação no meio da história aqui. Então o negócio vai ser o seguinte, eu vou chamar a nossa skill, que é PRD Writer. Lembrando que essa skill, o Cloud Code especificamente, ele consegue usar a skill como um comando, mas eu poderia escrever totalmente em linguagem natural pedindo para ele utilizar essa skill. E essa skill, de forma geral, ela não tem nada de mais, então eu poderia estar usando o Codex, o Gemini, isso basicamente é indiferente, obviamente que cada modelo ele vai trabalhar, vai gerar uma qualidade diferente, demora mais, demora menos, quantidade de tokens, mas eu vou utilizar aqui o Cloud Code, ok? E eu criei uma descrição aqui, tá? A básica que eu quero...

**[00:48]** Deixa eu só criar um arquivo bobo aqui pra que você leia a minha descrição. Escrevi de cabeça, assim. Que é o meu projeto, é chamado de VideoMax, onde é uma plataforma que o usuário pode fazer upload de vídeos, e nesse processo ele pode gerenciar seus vídeos, acessar e visualizar, ver a transcrição do vídeo, podendo clicar na minutagem, fazer com que o vídeo seja exibido naquele determinado momento, preciso ter gerenciamento de categorias, tags, e eu coloquei aqui, use o nome PRD e salve na pasta docs. Basicamente, o que eu estou colocando aqui para ele, são aqueles requisitos de input que a minha skill estava pedindo. Então, eu não preciso ficar necessariamente passando parâmetros aqui. Então, eu vou dar um colar aqui para a gente e vamos ver esse cara aqui rodando aqui. Então, deixa eu apagar esse arquivo aqui, a .md, e vou dar um enter aqui para a gente começar.

**[01:45]** O que ele vai fazer aqui nesse momento, no final das contas, é... Ele vai explorar o meu projeto, meu projeto praticamente não tem nada, é um Greenfield. Então, olha só o que ele fez. Entendimento, o VideoMax é uma plataforma web onde os usuários fazem upload dos vídeos, gerenciam sua biblioteca, incluindo categorias e tags, assistem aos vídeos com transcrição sincronizada e podem clicar em qualquer trecho da transcrição para pular para aquele momento específico do vídeo. Legal? Então, perceba que ele colocou o entendimento, ou seja, ele reescreveu um pouco o prompt que eu acabei de colocar. Aí ele explorou o diretório e aqui ele trouxe algumas coisas importantes. Contexto do projeto, é um novo projeto, Greenfield, sem código, documentação ou PRDs existentes. A pasta docs já existe, mas ela está vazia. E agora eu vou para a fase 2 de esclarecimento.

**[02:35]** Vou fazer perguntas, uma por vez, e entender profundamente o produto. Ele está escrevendo inteiro em português aqui, galera, porque a minha descrição foi em português. E aqui ele começa aquela história, olha só. Pergunta 1, o público-alvo e o contexto de uso. Ele coloca aqui, a plataforma é uma plataforma para pessoas individuais, cada usuário gerencia a sua própria biblioteca privada de vídeos, a plataforma educacional corporativa, onde organizações fazem um pilote para seus alunos, a plataforma compartilhamento público, tipo o YouTube, etc. Eu vou colocar que é a opção A aqui para mim. Se você perceber, o que acontece aqui é, Características dos vídeos. Qual o tipo de vídeo que você imagina? Aula gravada, palestra, reunião, videoconferência, tantos minutos, né?

**[03:26]** Videoaulas curtas, variado e tudo mais. E eu vou colocar aqui como se fosse aula gravada, ou eu posso escrever da forma que eu quiser. Eu vou colocar aqui... Posso colocar aulas, reuniões, qualquer tipo de vídeo, tá? E aqui ele pergunta qual que é o limite de tamanho. Eu vou colocar... 2 GB no máximo. Então, se você começa a perceber, ele vai passar por todo esse processo de entrevista. E aqui ele vai começar a cair. Como é que você vai gerar a transcrição? Vai ser feito automático? Vai utilizar o Whisper da OpenAI? Então perceba que ele já começa a fazer algumas perguntas aqui para mim. Então eu vou falar, eu vou colocar, vou usar o Whisper, eu vou colocar aqui a 1, eu vou colocar o Whisper, OpenAI.

**[04:26]** multi -idioma, vou colocar aqui, detecção, detecção automática. Daí ele está perguntando, a busca dentro da transcrição é importante para o MVP ou pode ficar para uma versão 2? Eu vou falar assim, eu quero busca, quero busca, por exemplo. Então, se você perceber, ele vai ficar iterando. Se eu for tendo dúvidas, ele vai colocar, e eu vou ficar nesse ciclo. aqui, categorias e tags é misto, como é que funciona, como é que não funciona isso faz sentido, então ele vai ficar nessa iteração ali meio que pra sempre, a gente vai ficar se eu continuar respondendo aqui, sei lá, meia hora dependendo do nível de granularidade e de especificação que eu posso dar pro nosso PRD obviamente que eu não vou fazer e ficar aqui na sua frente até o fim fazendo isso, então eu vou fechar esse vídeo e vou trazer pra você como é que ficou o meu PRD feito no final para que você entenda a estrutura de como tudo isso ficou.

**[05:25]** Beleza? Então vamos nessa.

---

← [Detalhes finais da Skill](../m02-sdd-fundamentos/fc09-m02-a09-detalhes-finais-da-skill.md) · [Entendendo o PRD gerado](../m02-sdd-fundamentos/fc09-m02-a11-entendendo-o-prd-gerado.md) →
