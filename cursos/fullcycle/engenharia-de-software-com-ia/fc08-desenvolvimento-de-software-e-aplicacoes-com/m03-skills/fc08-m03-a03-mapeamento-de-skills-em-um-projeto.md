---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 3
titulo: "Mapeamento de Skills em um projeto"
duracao: "04:12"
status: transcrita
conteudo_id: 17522
video_id: "31ce7277-5cb7-4585-bc05-b025e2491dbd"
temas: []
---

# Mapeamento de Skills em um projeto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Os problemas que as Skills resolvem](../m03-skills/fc08-m03-a02-os-problemas-que-as-skills-resolvem.md) · [Racionais para mapeamento](../m03-skills/fc08-m03-a04-racionais-para-mapeamento.md) →

## Resumo da plataforma

### Skills como decisão de arquitetura do projeto
Skills não são um adorno para dizer que um projeto usa IA; elas são um mecanismo de organização do conhecimento operacional que o agente não precisa carregar o tempo todo na janela de contexto. Retomando `CLAUDE.md` e `AGENTS.md`, esses arquivos continuam úteis para instruções gerais e comportamento base, mas tudo o que for colocado neles entra logo no início da sessão. Quando instruções especializadas ficam fora desse carregamento inicial e são ativadas apenas quando necessário, o uso de contexto se torna mais eficiente e a interação tende a ganhar assertividade.

### Custo de não mapear Skills
Um projeto sem skills pode desperdiçar tokens e, ao mesmo tempo, reduzir a qualidade das respostas da IA durante o desenvolvimento. O problema não é apenas custo: sem segmentação por capacidade, o agente recebe menos orientação específica para tarefas recorrentes ou especializadas do domínio do projeto. Isso aumenta a chance de respostas genéricas, decisões menos precisas e menor aproveitamento da ferramenta no fluxo de trabalho.

### Nem toda possibilidade vira exagero
A existência de suporte a skills nas ferramentas atuais não significa criar skills artificialmente para qualquer detalhe irrelevante. O critério correto não é “usar por usar”, mas reconhecer que praticamente todo projeto de software possui áreas, tarefas ou regras que se beneficiam de especialização contextual. Quando nenhuma skill é mapeada, o mais provável não é que o projeto seja simples demais, e sim que suas oportunidades de especialização ainda não foram identificadas.

### Mapeamento de Skills como racional de análise
Mapear skills significa olhar para o projeto e perguntar quais capacidades especializadas fazem sentido naquele contexto específico. Essa análise não parte da ferramenta, mas do próprio software: tipo de sistema, natureza das tarefas, recorrência de decisões e necessidade de instruções que não devem ocupar contexto permanente. O objetivo do mapeamento é transformar a percepção difusa de “talvez aqui caiba uma skill” em um critério explícito para decidir onde a IA deve operar com apoio especializado.

### Tipos de software como ponto de partida
Um racional útil para descobrir skills começa pela classificação do tipo de software em desenvolvimento. Sistemas diferentes concentram necessidades diferentes de orientação, e isso altera quais especializações devem existir. Em vez de tentar inventar skills de forma abstrata, o caminho mais sólido é partir da estrutura e do perfil do projeto para identificar onde a IA precisa de contexto adicional sob demanda.

## Transcrição

**[00:01]** Bom, pessoal, agora que a gente deu para entender a ideia e o porquê existem as skills, e somente para você saber, quem criou a ideia das skills foi a Anthropic, que lançou isso no Cloud Code, mas daí assim, em seguida, todo mundo já saiu suportando. Então, hoje, se você pegar o Codec, se você pegar o GitHub Copilot, se você pegar o Cursor, se você pegar praticamente todos os caras de desenvolvimento hoje, eles já suportam skills também, tá bom? Então, o que acontece é o seguinte, quando a gente vai começar um novo projeto, ou se você já tem um projeto atual e você fala, a partir de agora eu vou utilizar esse projeto para trabalhar ali usando o IA, você tem que entender o quê? Se você não está usando skill nesse projeto, pode ser que você esteja gastando token à toa, ou pode ser que você não esteja tirando todo o proveito que você tem na hora de fazer o desenvolvimento com a sua aplicação utilizando o IA. A gente chegou e falou bastante sobre cloud.md, agents.md, onde a gente coloca ali tudo o que a gente pode, de uma forma sucinta, como o agente vai se comportar. Mas isso é carregado imediatamente na hora que o agente mais o início da sessão dele, né? Agora, se a gente pegasse tudo isso e colocasse ali no agents.md, no cloud.md, etc., o que que iria acontecer no meio dessa história?

**[01:42]** tudo isso iria direto à janela de contexto, tá? Então, quando a gente está pensando e começando um projeto, além de a gente ter aquela preparação toda que nós temos ali com um CloudMD, um Agents.MD, é a gente pensar aonde que eu vou colocar Skills no meu projeto. E aí que vem o ponto que muitas pessoas acabam falando. só porque existe a possibilidade de utilizar skill, não significa que eu tenho que usar uma skill. Tem gente que fala assim, você está se forçando a usar uma skill só para tentar dizer que o seu projeto utiliza skill. E a minha resposta para essa é muito diferente. Na realidade é, provavelmente, se você não está usando nenhuma skill no seu projeto, Provavelmente, o nível de assertividade que a IA vai ter para trabalhar no seu projeto vai ser menor. Provavelmente, no seu projeto, você pode ter diversas skills. Eu duvido muito que hoje em dia tenha algum projeto de desenvolvimento de software que não precise ter a utilização de uma skill. E aí que é o grande ponto.

**[02:59]** Como muitos desenvolvedores não conhecem Skills ou já ouviram falar, mas acabam pensando, ah, eu não preciso disso ou não preciso daquilo, acaba ficando difícil até mesmo de escolher qual Skill a gente vai colocar no projeto, tá? Então, por isso, Eu criei aqui um racional para você pensar, olhando agora ali na frente de um projeto que você tem, quais skills que você poderia ou que fazem sentido estar no seu projeto. A dica que eu dou para você, e aí pode ser controverso novamente, é enfim, você precisa de skills no seu projeto. Eu quase que duvido que exista um projeto de desenvolvimento de software que você não tenha que ter algum tipo de skill, tá? Então, se você não tem nenhum, provavelmente você está deixando aí, vamos dizer, dinheiro na mesa, token na mesa, tá? Então, qual que é um dos racionais para a gente pensar em relação a isso, tá? Em relação aos tipos de software. E para esse tipo de racional começar a fazer sentido, eu acho que vale a pena eu agrupar alguns desses em vídeos separados pra gente não ficar com vídeos muito longos aqui, tá? Então, vamos seguir a partir disso aí.

---

← [Os problemas que as Skills resolvem](../m03-skills/fc08-m03-a02-os-problemas-que-as-skills-resolvem.md) · [Racionais para mapeamento](../m03-skills/fc08-m03-a04-racionais-para-mapeamento.md) →
