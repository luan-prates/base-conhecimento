---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 11
titulo: "Simplificando código implementado"
duracao: "09:43"
status: transcrita
conteudo_id: 17714
video_id: "cba3ca70-cfa6-4b7b-8d99-ca5ac4507f0d"
temas: []
---

# Simplificando código implementado

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Feedback do projeto e ajustes nas rules](../m08-projeto-pratico-workflow-base/fc08-m08-a10-feedback-do-projeto-e-ajustes-nas-rules.md) · [Fazendo commits com IA](../m08-projeto-pratico-workflow-base/fc08-m08-a12-fazendo-commits-com-ia.md) →

## Resumo da plataforma

### Simplificação após a implementação
Implementar não encerra o trabalho de melhoria do código. Mesmo com um workflow bem planejado, a saída gerada por IA continua sujeita a redundâncias, escolhas pouco elegantes e pequenos desvios de qualidade que não chegam a quebrar o sistema, mas degradam a base ao longo do tempo. A etapa de simplificação existe para atacar esse tipo de problema antes do commit. O fluxo correto é: implementar, simplificar com IA, revisar manualmente e só então consolidar a mudança.

### A skill `/simplify`
O Cloud Code já fornece uma skill de simplificação que executa code review e cleanup sobre os arquivos modificados. O foco dela se organiza em três eixos: reuso de código, qualidade e eficiência. Em vez de replanejar a fase ou criar uma skill nova, o comando `/simplify` aplica uma revisão direcionada ao diff atual. Isso reduz atrito operacional e transforma a simplificação em uma etapa barata do workflow.

### Revisão orientada ao diff pendente
A skill trabalha sobre arquivos ainda não commitados, porque depende do conjunto de mudanças detectado no `git diff`. Se o código já foi commitado, a ferramenta pode concluir que não há nada para revisar. Essa restrição é importante porque a análise é contextual: ela compara o estado atual do repositório com as alterações pendentes e propõe ajustes exatamente nesse recorte. O resultado é uma revisão mais objetiva do que uma inspeção genérica do projeto inteiro.

### Subagentes especializados
Retomando o uso de subagentes já visto anteriormente, a simplificação distribui o trabalho entre três frentes paralelas. Um agente procura oportunidades de reuso e duplicação; outro busca problemas de qualidade, como code smells e práticas inconsistentes; o terceiro avalia eficiência, incluindo padrões como N+1 e operações que poderiam rodar em paralelo. Cada agente opera no próprio contexto e devolve um relatório ao agente principal, que consolida e aplica as mudanças.

### Portabilidade da skill entre ferramentas
A skill é curta e relativamente portátil, mas depende de detalhes da ferramenta hospedeira. O campo `agentToolName`, por exemplo, é uma variável específica do Cloud Code e pode precisar ser removido ou adaptado em outros ambientes. O suporte a subagentes também varia: algumas ferramentas executam agentes em paralelo, enquanto outras operam de forma sequencial. No GitHub Copilot, esse comportamento exige o uso do CLI e configuração adicional, como front matter para subagents.

### Execução prática do comando
A execução não exige modo de planning nem preparação extra. O comando `/simplify` identifica os arquivos alterados, faz um `git diff`, dispara os subagentes e depois apresenta um sumário com as correções sugeridas ou aplicadas. Como a análise percorre múltiplos arquivos e contextos, o consumo de tokens pode ser relevante mesmo em mudanças pequenas. Isso mostra que simplificação automática não é gratuita, mas ainda assim pode compensar pelo ganho de consistência.

### Tipos de simplificação encontrados
Uma parte importante da simplificação é remover redundâncias que não são bugs, mas aumentam ruído. Um exemplo é manter um `optional chaining` desnecessário quando o valor padrão já foi definido em `app.config.ts`; o sistema continua funcionando, porém o código fica mais verboso e menos claro. Outro caso é eliminar placeholders e comentários que não agregam mais informação, como marcações para seeds já previstas pela estrutura atual. Essas mudanças reduzem atrito cognitivo sem alterar comportamento funcional.

### Falsos positivos na revisão automática
Nem toda sinalização da IA representa um problema real. No caso do `data source`, a leitura de `database config` fora do carregamento completo do Nest foi marcada como suspeita, mas isso é aceitável quando o objetivo é executar apenas comandos do TypeORM, como `migration:run`. Esse tipo de falso positivo reforça por que a revisão humana continua obrigatória: a IA acelera a triagem, mas a decisão final depende do entendimento arquitetural do projeto.

### Simplificação como etapa recorrente do workflow
A simplificação não substitui revisão humana nem encerra o uso de IA após a implementação. Depois dela, ainda faz sentido revisar manualmente, commitar e submeter o código a novas verificações em pull request, inclusive com foco em bibliotecas e riscos como supply chain attacks. O workflow com IA fica mais robusto quando a ferramenta participa de várias etapas com objetivos diferentes: planejar, implementar, simplificar e revisar novamente sob outros contextos.

## Transcrição

**[00:00]** Nesta aula, nós vamos executar uma tarefa de simplificação. Não é porque planejamos e implementamos que nós não podemos simplificar o que foi feito. Nunca pense que com o melhor workflow do mundo para o seu projeto, que a IA vai fazer as coisas 100% se não existe um código. Sempre você pode fazer alguma mudança, alguma melhoria. Então, aqui é o momento para fazer com que a IA implemente... a IA faça a revisão. Ok? Depois, você faz a revisão como deve e faz o commit. A ideia é essa. E nós poderíamos criar um plano, usar skills lá do skills.sh, mas o Cloud Code já tem uma skill.

**[00:51]** Eu vou pegar o mesmo Cloud Code System Prompts. Nós temos aqui a skill simplify. É uma skill que vai ser invocada pelo usuário, nós vamos digitar /simplify e ela vai fazer um code review e cleanup. A ideia dela é pegar os arquivos modificados e fazer uma revisão para reuso, qualidade e eficiência. São esses três pilares. Na verdade, ele vai lançar até três agentes para realizar esses reparos. E ele conserta qualquer problema que for encontrado. A ideia dele é pegar os arquivos que estão para ser comitados. Então você não pode comitar os seus arquivos, senão ele vai ver que não tem nenhuma mudança a ser feita, nenhuma correção. Aí ele vai lançar esses três agentes nessa fase 2.

**[01:38]** Primeiro ele identifica as mudanças, aí ele lança três agentes. Um de reuso de código, outro de qualidade e outro de eficiência. A ideia é buscar se tem código duplicado que pode ser reusado, code smells que são bem comuns de acontecer. Às vezes, nós temos boas práticas que não são implementadas, aqueles problemas de N mais 1. Nós podemos ter, às vezes, um código que vai fazer um monte de consultas no banco de dados. Tem uma parte aqui de paralelismo, essa aqui, que às vezes tem operações que podem acontecer de forma paralela. Então, ele tem... Vários pontos que vão ser verificados, e isso vai ser leve, porque cada agente vai trabalhar dentro do seu contexto, depois ele só retorna o resultado para o agente principal.

**[02:31]** E aqui tem a fase 3, para esperar os três agentes completarem, então temos ali um panorama de tudo o que aconteceu. Olhando para essa skill, é uma skill muito simples, né? Simples até demais. Apenas 56 linhas. A princípio ela roda em qualquer ferramenta, mas nós temos que prestar atenção em dois detalhes. O primeiro, esse agentToolName é uma variável do próprio Cloud Code, que ele vai colocar o nome do agente, mas você pode retirar isso aqui ou colocar como a ferramenta que você trabalha tem essa variável, Um valor como esse. Então você precisa olhar, por exemplo, para o cursor ou para o...

**[03:19]** GitHub, por exemplo, GitHub Co-Pilot. E a questão dos três agentes? Hoje, a maioria das ferramentas principais trabalha com sub-agentes, mas aqui eu coloco asterisco para o Co-Pilot, porque o Co-Pilot do modo padrão não trabalha. Ele trabalha de forma sequencial, ele não vai lançar três agentes em paralelo. Então, você tem que usar o Co-Pilot CLI. Você tem que usar esse cara para ter esse suporte. Aí ele lança esses três agentes. A questão é que, por exemplo, no Co-Pilot, você teria que colocar um front matter para explicar que isso iria para subagents, então o ponto é que você tem que olhar certas configurações para extrair o melhor de uma ferramenta como essa.

**[04:08]** Mas a ideia é justamente verificar reuso do código, qualidade, verificar questões de segurança e eficiência. Que vão olhar para a performance do que está sendo feito, por exemplo, essa questão aqui do N mais 1 e outras questões também. Então nós podemos chegar aqui no nosso código, eu estou com o Sonnet no Medium e Forte, não precisa de nada além do que é isso. É só fazer um /simplify, porque ela já faz parte do Cloud Code. Mas como você já está tendo acesso a um repositório como esse, você pode pegar essa skill, colocar no seu baú de skills para poder fazer o reuso também. Então, vamos rodar. Esse cara não precisa colocar em nenhum modo planning ou nada disso.

**[04:57]** Ele já vai lançar esses três agentes e já vai fazer as modificações. Eu vou colocar aqui para aceitar. Todas as edições já de uma vez, porque aí ele já vai fazendo tudo de forma automática. Então, olha o que ele está fazendo. Ele vai fazer um git diff, vai mostrar uma série de arquivos que estão modificados, e aí ele vai lançar agora os três subagentes. Vamos aguardar o resultado dele. Ele está escaneando outros arquivos que estão modificados também. E aqui está, então temos o agente de reuso, o de qualidade de código e de eficiência. Na verdade, como não temos muitas coisas, então vai ser executado bem rápido, mas veja que ele está gastando até uma quantidade expressiva de tokens, 28 mil aqui no caso do reuso.

**[05:56]** Então, ele vai explorar tudo isso aqui, ele ainda não fez nenhuma modificação nos arquivos, ele vai passar o resultado. Para o agente principal, e aí ele vai fazer as execuções necessárias, se é que ele encontrou alguma coisa. Aqui ele mostra o sumário do que ele vai fazer, é algo bem simples, então eu tenho aqui um optional chaining que não tem necessidade, é redundante, porque no app config.ts já definimos que o default é a porta 3000, são essas coisas que acabam acontecendo, porque aqui eu já defini que é 3000. Agora, por que ele está fazendo 3000 aqui também? Isso não é um erro. Não vai causar nenhum dano ao sistema, mas são coisas desnecessárias.

**[06:43]** Depois isso vai tendo um acúmulo de juros. Tem aqui o placeholder para futuras partes, ele acabou removendo. Aqui não precisaria, ele acabou removendo o comentário, porque ele acabou percebendo que é desnecessário, porque as nossas seeds viriam aqui. Qual é o outro ponto que ele identificou? Agora o meu Cloud Code ficou zoado. No data source está sendo chamado database config diretamente, porque nós temos o database config, que é esse carinha aqui, ele está sendo chamado usando a parte do Nest.

**[07:34]** Aí é um falso positivo, eu já ia falar isso, isso aqui não tem problema, porque nós não precisamos carregar o framework do Nest para rodar apenas o TypeORM com os comandos de migração. Migration run e etc. Não tem problema, é só um pacote, uma mera coincidência, na verdade uma conveniência que nós estamos tendo. E tem o nome do database que vamos ver a modificação que ele fez. Não entendi qual é a modificação que ele acabou fazendo aqui, porque ele fez a modificação no name.test, tirou o optional chaining.

**[08:23]** Na verdade ele só implementou essas duas questões aqui, ele não considerou que... Isso aqui é apenas coisas que ele encontrou, mas apenas duas correções reais. Então, é isso. Não tínhamos muito código também, mas esse é o ponto. Então, voltando aqui para o nosso diagrama, temos a simplificação executada, muito mais qualidade no que foi implementado, aí sim eu vou fazer o commit. Então agora as coisas ficaram mais claras, fizemos toda a fundação da IA, o planejamento, ainda temos uma etapa que a IA vai fazer a revisão, fazemos a nossa revisão, que obviamente nós não vamos fazer ali, nem há nada a ser revisado, aí fazemos o commit e ainda num processo de pull request poderíamos ter aqui a revisão da IA novamente, vendo outros contextos, vendo...

**[09:22]** Se as bibliotecas utilizadas já não estão incorrendo em ataque de supply chains, tem sido bem comum, e outras questões também. Então, veja que o workflow acaba usando IA em várias etapas. Não significa que implementou, acabou o uso da IA, não. Então, fechamos essa primeira parte.

---

← [Feedback do projeto e ajustes nas rules](../m08-projeto-pratico-workflow-base/fc08-m08-a10-feedback-do-projeto-e-ajustes-nas-rules.md) · [Fazendo commits com IA](../m08-projeto-pratico-workflow-base/fc08-m08-a12-fazendo-commits-com-ia.md) →
