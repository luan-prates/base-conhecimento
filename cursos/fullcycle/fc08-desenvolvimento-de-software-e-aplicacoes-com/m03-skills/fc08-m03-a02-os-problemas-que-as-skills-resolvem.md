---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 2
titulo: "Os problemas que as Skills resolvem"
duracao: "08:40"
status: transcrita
conteudo_id: 17521
video_id: "0de5137a-e2a1-4716-9b83-1e080cf7b8dc"
temas: []
---

# Os problemas que as Skills resolvem

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Introdução ao Project Skills](../m03-skills/fc08-m03-a01-introducao-ao-project-skills.md) · [Mapeamento de Skills em um projeto](../m03-skills/fc08-m03-a03-mapeamento-de-skills-em-um-projeto.md) →

## Resumo da plataforma

### Skills como capacidades especializadas do agente
Skills são capacidades adicionais fornecidas ao agente para executar tarefas de domínio específico, seguindo padrões do projeto, da empresa ou de uma função técnica particular. Isso inclui comportamentos como atuar como code reviewer, aplicar boas práticas em Next.js ou estruturar componentes React com mais consistência. Embora quem execute o skill seja o agente de IA, pensar em Project Skills faz sentido no fluxo de desenvolvimento porque a definição dessas capacidades faz parte da preparação do projeto.

### O problema que skills resolvem
O ponto central não é apenas adicionar comportamento ao agente, mas evitar que todo o conhecimento especializado fique carregado o tempo inteiro. Quando instruções muito específicas são colocadas diretamente no contexto inicial, elas competem com o espaço necessário para programar. Skills resolvem esse problema ao separar conhecimento especializado do contexto base e ativá-lo apenas quando ele realmente é necessário.

### Carregamento on-demand
O comportamento padrão de um skill é ser carregado on-demand, isto é, somente quando existe uma necessidade concreta relacionada àquela capacidade. O agente não precisa manter no contexto ativo todas as instruções de code review, React, Python ou padrões internos ao mesmo tempo. Esse carregamento sob demanda reduz desperdício de contexto e torna o uso de tokens mais eficiente.

### Janela de contexto como recurso limitado
A janela de contexto é o espaço finito em que o agente mantém instruções, histórico e artefatos necessários para continuar trabalhando. Esse espaço já começa parcialmente ocupado por elementos como system prompt, memory, arquivos de apoio como `CLAUDE.md`, descrições de servidores MCP, lista de agentes e descrições de skills. Se muito conteúdo especializado for incluído desde o início, sobra menos espaço útil para a tarefa principal de desenvolvimento.

### Custo inicial e custo operacional de contexto
Uma sessão pode começar com uma parcela relevante da janela de contexto já consumida antes mesmo da primeira solicitação útil. Além disso, quando o contexto se aproxima do limite, o agente precisa reservar tokens para compactar histórico e manter a conversa viável. Isso reduz ainda mais a área efetivamente disponível para produção de código e encurta a duração útil da sessão.

### Por que on-demand muda o jogo
Retomando o cenário em que o agente alterna entre code review, React e Python, carregar tudo de uma vez faria o contexto nascer inflado. Com skills on-demand, o agente consome tokens apenas para conhecer a existência e a descrição dessas capacidades, trazendo o conteúdo detalhado somente quando a tarefa exigir. O efeito prático é mais espaço para raciocínio, mais fôlego de sessão e menor desperdício de tokens.

### Skill como prompt executável
Um skill, no fim das contas, também é uma forma de prompt especializado. Por isso, alguns ambientes de codificação permitem não apenas o carregamento automático sob demanda, mas também a invocação explícita dessa capacidade. Essa possibilidade é útil quando o desenvolvedor quer garantir que um comportamento específico seja aplicado naquele momento.

### Execução forçada por comando
Em ferramentas como o Cloud Code, um skill pode aparecer como `slash command`, permitindo sua execução manual por meio de um comando iniciado com barra. Nesse caso, o skill deixa de depender apenas da decisão automática do agente e passa a poder ser acionado diretamente pelo usuário. O modelo principal continua sendo on-demand, mas essa variação oferece controle adicional em cenários em que a ativação precisa ser explícita.

## Transcrição

**[00:01]** Bom, pessoal, vamos lá então. A primeira coisa que talvez alguém estranhe é que você vai perceber que eu escrevi aqui Project Skills, tá? E por que eu escrevi Project Skills? Na realidade, quem executa e utiliza um skill é um agente de A, tá? Mas o nosso ponto principal aqui é a gente ter, na realidade, o passo a passo para a gente iniciar um projeto de desenvolvimento com o IA. E uma das partes dessa definição, na hora que você vai trabalhar com o seu projeto, é ter os skills que vão ser necessários para a gente codificar, tá? Então, somente para deixar claro, quem utiliza skill é o agente, mas eu estou chamando isso aqui de Project Skills, porque é uma outra etapa que a gente tem para trabalhar ali com o desenvolvimento com o IA, né? A gente teve uma etapa muito importante que é em relação à parte ali do Cloud MD, né? Por exemplo, o Agents MD, normalmente você vai criar um link simbólico ali para ajudar, mas a parte de skills, ela é extremamente relevante, tá? Então, vamos lá Ali vamos lá, começar do começo, né? Então, o que são Skills aqui no final das contas? Os Skills são habilidades que poderão ser informadas ao agente para resolver tarefas de domínio específicos, tá? Então, esse tipo de coisa, É muito válido, por quê? Porque, às vezes, você quer que o agente se comporte para fazer algo específico da sua empresa ou do seu projeto naquele padrão que você está trabalhando, ok? Mas, muitas vezes, você quer que o agente se comporte com, por exemplo, um code reviewer. E um code reviewer, muitas vezes, tem que ter habilidades, tem que ter uma metodologia para fazer.

**[01:52]** Ou, às vezes, você quer que um agente tenha um super poder, um skill, para que ele consiga desenvolver uma aplicação com Next.js utilizando boas práticas. Ou ele vai entender de React para conseguir desenvolver os componentes da melhor forma possível. Ou seja, A gente vai falar por categorizações daqui a pouco, tá? Mas o importante é que quando você tem algo específico e não de codificação ou algo geral, os skills são algo ali que fazem muita diferença, tá? Então, o que acontece? E aqui que é onde muitas pessoas acabam não entendendo a importância e o conceito de como os skills são utilizados, tá? Então é o seguinte, os skills normalmente são carregados, tá? Carregados, carregados, tá? On-demand, ou seja, Toda vez que o agente carrega uma skill, ele vai carregar somente porque ele tem uma necessidade. O agente carrega uma skill somente quando há necessidade de executar alguma tarefa relacionada com a skill. E por que isso muda muito o jogo, galera? Por conta dessa palavrinha aqui, On Demand. E por que eu estou dizendo isso?

**[03:15]** Quando a gente está desenvolvendo, uma das nossas maiores brigas, entre aspas, com o agente de A, é a janela de contexto limitada. Então, novamente, eu tenho aqui a minha janela de contexto limitada, e aqui é onde o agente tem todas as coisas que ele precisa para trabalhar. Agora, qual é o grande ponto? Se todas as guidelines, se todas as informações que você tiver ali são necessárias para o agente ler, para ele desenvolver seu projeto, esse agente já vai nascer ocupando isso aqui da sua janela de contexto. Então, você só vai ter esse pedaço aqui para quê? Para programar. Mas você vai perceber também que acontece o seguinte, quando a gente é iniciado, ele tem o quê? Um system prompt, que já vem nele, que é o cara da codificação.

**[04:19]** Além disso, fora o System Prompt, o que vai existir aqui? A memory dele, sei lá, o Cloud MD que ele vai utilizar. Além disso, o que a gente vai ter aqui e depois a gente pode falar? Servidores MCP. Então, ele vai ter que carregar e ler as descrições dos servidores MCP e isso consome token. Depois disso também, ele tem a lista de agentes que ele tem que carregar, aí ele tem a lista de skills que ele tem que carregar, tá? E eu não estou dizendo que é essa a proporção, mas, na realidade, às vezes, só de você começar uma sessão, você pode ter, na realidade, sei lá, 20% da janela de contexto ocupada. Então, você vai dar oi, você já foi embora com 20% da sua janela de contexto.

**[05:10]** Mas tem uma outra coisa no meio dessa história, que é o seguinte, quando a gente está programando e a janela de contexto está acabando, o agente, para ele conseguir compactar a sua mensagem, o histórico, para ele poder continuar a conversa, ele precisa de tokens para fazer esse processo. Então, o que acontece? Quando a gente começa a chegar mais ou menos aqui, para compactar, acabando a nossa janela de contexto, ele precisa de em torno de 15%, de 15% a 20%, na realidade, eu acho que de 15% a 20%, na realidade, de 75% a 80 e poucos por cento de espaço aqui reservado para ele, para quê? Para ele conseguir fazer a compactação. Então, quando você vai ver, você vai ter isso aqui só para trabalhar com a gente, e aqui é menos espaço, e menos sessões. E fora que tudo isso aqui vai gastando sempre mais tokens, tá? Agora, imagina que eu preciso que o agente faça um Code Review, depois ele programa em React, depois ele trabalha com Python, depois ele faz isso e aquilo. Se eu pegar toda essa informação e jogar na janela de contexto, só para dar oi para ele, a gente vai ter tudo isso culpado. Então, a nossa ideia aqui é o quê? Que quando nós trabalhamos com skill, O agente vai gastar uns tokens com skill, mas ele vai gastar um token somente para listar e saber as descrições que cada skill tem.

**[06:48]** Então, isso aí é um ponto importante aqui pra você conseguir entender. Então, pelo fato das skills serem carregadas on-demand, significa que você não vai sair dando um oi pra um agente carregando tudo quanto é coisa ali que ele precisa saber. Beleza? Então, isso faz muita diferença, tá pessoal? Hoje em dia, muita gente sabe de como é que funciona uma skill, ou já ouviu falar em skill, mas acaba esquecendo desse detalhe e por isso que as skills nasceram no final das contas, tá? Então, isso aí é muito importante. Agora, tem um outro detalhe interessante no meio dessa história, que é o seguinte, tá? Em alguns softwares de codificação, o pessoal, eles resolveram ir um pouquinho mais longe. Que é o seguinte, normalmente, uma skill é carregada on-demand.

**[07:38]** Mas, às vezes, você pode querer forçar o agente a utilizar uma determinada skill. Porque, no final das contas, uma skill não deixa de ser um prompt. Então, por exemplo, e aqui eu estou dando um exemplo do Cloud Code, o que ele permite aqui? Ele permite que você tenha um slash command. Então, você vai dar um barra ali no Cloud Code, onde tem diversos comandos que você pode executar, e um desses comandos vai aparecer a skill. E na hora que aparece skill, você pode executar uma skill como se ela fosse um comando. Então, isso aí é importante para você saber. Então, a skill, mas o objetivo dela principal é trabalhar on-demand. Existem algumas variações e a gente vai falar sobre isso também em relação à parte de agentes. Mas vamos lá, eu acho que esses aqui são os conceitos principais e daí tem as exceções e a gente vai falar sobre isso. Fechou?

**[08:38]** Abraço e vamos nessa!

---

← [Introdução ao Project Skills](../m03-skills/fc08-m03-a01-introducao-ao-project-skills.md) · [Mapeamento de Skills em um projeto](../m03-skills/fc08-m03-a03-mapeamento-de-skills-em-um-projeto.md) →
